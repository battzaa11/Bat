# Bat Terminal

A small, self-hosted web terminal so you can run `claude` (Claude Code) from
Safari on an iPad — no terminal app required. It's a Node server that opens a
real shell (via `node-pty`) and streams it over a WebSocket to an
[xterm.js](https://xtermjs.org/) frontend, installable as a home-screen PWA.

It needs to run on a machine that already has a shell and Node available —
your Mac, a Linux box, a cloud VM, a Raspberry Pi, etc. The iPad only ever
runs the browser tab; all commands execute on that host.

## Why build this instead of using an app

If you just want the fastest path, use an existing terminal/SSH app (Blink
Shell, Termius, a-Shell) or `claude.ai/code` in Safari, which needs no
terminal at all. This project exists for when you want a fully custom,
self-hosted terminal you control end-to-end — e.g. a persistent session tied
to one host, your own key bar, your own auth.

## Setup

Requires Node.js 18+ on the host machine. `node-pty` is a native module, so
you'll also need build tools: `python3`, `make`, and a C++ compiler (Xcode
Command Line Tools on macOS, `build-essential` on Debian/Ubuntu).

```bash
npm install
npm run gen-token        # prints a random token
cp .env.example .env     # then paste the token into AUTH_TOKEN=
npm start
```

By default it listens on `http://localhost:3000`.

## Exposing it to your iPad with Tailscale

**Do not expose this directly to the public internet over plain HTTP.**
Anyone with the token gets a full shell on the host — treat the token like an
SSH password. Tailscale solves this by keeping traffic entirely on your
private tailnet (a VPN mesh between your own devices) instead of the public
internet, and can also hand you a real `https://` URL for free.

You need Tailscale installed and signed in on **two** devices: the host
running `npm start`, and your iPad.

### 1. Install Tailscale on the host

- **macOS**: `brew install --cask tailscale` (or the App Store app), then
  open it and sign in. Or the CLI-only route:
  ```bash
  curl -fsSL https://tailscale.com/install.sh | sh
  ```
- **Linux**:
  ```bash
  curl -fsSL https://tailscale.com/install.sh | sh
  sudo tailscale up
  ```
  Follow the printed login URL to authenticate.

Verify it's connected:

```bash
tailscale status
```

### 2. Start Bat Terminal, then expose it over HTTPS

```bash
npm start                 # in one terminal, leave it running
npm run serve:tailscale   # in another terminal, on the same host
```

The second command runs `tailscale serve --bg <port>` for you (reading
`PORT` from `.env`, defaulting to 3000) and prints your tailnet's HTTPS URL,
something like:

```
https://your-host-name.your-tailnet.ts.net/
```

That URL is only reachable from devices on your tailnet — nothing is public.
Tailscale also terminates TLS for you, so the WebSocket automatically
upgrades to `wss://` correctly.

To stop exposing it later: `tailscale serve --https=443 off`.

### 3. Install Tailscale on the iPad

Install **Tailscale** from the App Store, sign in with the same account used
on the host, and make sure it shows Connected.

### 4. Connect from Safari

Open the `https://your-host-name.your-tailnet.ts.net/` URL from step 2 in
Safari on the iPad — see "Using it on iPad" below for entering the token and
installing it as a home-screen app.

### Alternatives to Tailscale

If Tailscale doesn't fit (e.g. you want a link you can share without
installing anything on the other device), two other options:

- **Cloudflare Tunnel**: `cloudflared tunnel --url http://localhost:3000`
  gives a public HTTPS URL with TLS handled for you. Add Cloudflare Access
  in front if you want a second auth layer beyond the token.
- **Reverse proxy with TLS** (Caddy, nginx): point a domain at the host and
  let Caddy fetch a Let's Encrypt cert automatically, proxying to
  `localhost:3000` (make sure WebSocket upgrade headers are passed through).

## Using it on iPad

1. Open the URL in Safari and enter your token.
2. Tap the Share icon → **Add to Home Screen**. This installs it as a
   standalone PWA (no browser chrome, fills the screen).
3. Launch it from the home screen. The bottom key bar gives you Esc, Tab,
   Ctrl, Alt, and arrow keys — things the iPad's on-screen keyboard doesn't
   have. Tap `ctrl` then a letter key (or type one) to send a control
   sequence; tap `alt` the same way for a meta sequence.
4. In the shell, install and run Claude Code as usual:
   ```bash
   npm install -g @anthropic-ai/claude-code
   claude
   ```

The token is cached in the browser's `localStorage` on that device so you
don't have to retype it every time.

## Security notes

- This is a single-user, dev-use tool: one shared token grants one shell per
  WebSocket connection, with no per-user accounts or audit log.
- Rotate the token (`npm run gen-token`, update `.env`, restart) if you
  think it's leaked.
- For anything beyond solo/personal use, put a stronger auth layer in front
  (e.g. Cloudflare Access, an mTLS-only reverse proxy) rather than relying on
  the token alone.

## Project layout

```
server/index.js   Express + ws + node-pty backend
public/           xterm.js frontend, PWA manifest, iPad key bar
scripts/          gen-token helper
```
