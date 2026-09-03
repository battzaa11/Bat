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

## Exposing it to your iPad

**Do not expose this directly to the public internet over plain HTTP.**
Anyone with the token gets a full shell on the host — treat the token like an
SSH password, and always serve it over TLS (`https://` / `wss://`).

Recommended options, easiest first:

- **Tailscale** (recommended): install Tailscale on the host and on the
  iPad, then open `http://<host>.<your-tailnet>.ts.net:3000` from Safari.
  Traffic stays on your private tailnet — no public exposure, and you can
  skip TLS setup since it's not internet-facing. Enable Tailscale Serve/HTTPS
  if you want a real `https://` URL.
- **Cloudflare Tunnel**: `cloudflared tunnel --url http://localhost:3000`
  gives you a public HTTPS URL with TLS handled for you. Fine for solo use;
  add Cloudflare Access in front of it if you want a second auth layer.
- **Reverse proxy with TLS** (Caddy, nginx): point a domain at the host and
  let Caddy get you a Let's Encrypt cert automatically, proxying to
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
