require('dotenv').config();

const path = require('path');
const crypto = require('crypto');
const http = require('http');
const express = require('express');
const WebSocket = require('ws');
const pty = require('node-pty');

const PORT = process.env.PORT || 3000;
const AUTH_TOKEN = process.env.AUTH_TOKEN;
const SHELL_CMD = process.env.SHELL_CMD || process.env.SHELL || 'bash';

if (!AUTH_TOKEN || AUTH_TOKEN.length < 16) {
  console.error(
    'AUTH_TOKEN is not set (or too short). Refusing to start without a real token.\n' +
      'Generate one with `npm run gen-token` and put it in .env as AUTH_TOKEN.'
  );
  process.exit(1);
}

function tokenMatches(candidate) {
  const a = Buffer.from(candidate || '');
  const b = Buffer.from(AUTH_TOKEN);
  if (a.length !== b.length) return false;
  return crypto.timingSafeEqual(a, b);
}

const app = express();

app.use(express.static(path.join(__dirname, '..', 'public')));
app.use('/vendor/xterm', express.static(path.join(__dirname, '..', 'node_modules', '@xterm', 'xterm')));
app.use(
  '/vendor/xterm-addon-fit',
  express.static(path.join(__dirname, '..', 'node_modules', '@xterm', 'addon-fit'))
);
app.use(
  '/vendor/xterm-addon-web-links',
  express.static(path.join(__dirname, '..', 'node_modules', '@xterm', 'addon-web-links'))
);

const server = http.createServer(app);
const wss = new WebSocket.Server({ noServer: true });

server.on('upgrade', (req, socket, head) => {
  let url;
  try {
    url = new URL(req.url, `http://${req.headers.host}`);
  } catch {
    socket.destroy();
    return;
  }

  if (url.pathname !== '/ws') {
    socket.destroy();
    return;
  }

  // Reject cross-site WebSocket connections. Non-browser clients send no Origin.
  const origin = req.headers.origin;
  if (origin) {
    let originHost;
    try {
      originHost = new URL(origin).host;
    } catch {
      originHost = null;
    }
    if (originHost !== req.headers.host) {
      socket.write('HTTP/1.1 403 Forbidden\r\n\r\n');
      socket.destroy();
      return;
    }
  }

  wss.handleUpgrade(req, socket, head, (ws) => {
    wss.emit('connection', ws, req);
  });
});

// Never hand server-only secrets to the shell.
function shellEnv() {
  const env = { ...process.env };
  delete env.AUTH_TOKEN;
  return env;
}

const AUTH_TIMEOUT_MS = 5000;

// The token is sent as the first WebSocket message (not in the URL, which
// would end up in logs and history). The shell starts only after it checks out.
wss.on('connection', (ws) => {
  let term = null;

  const authTimer = setTimeout(() => {
    if (!term) ws.close(4401, 'auth timeout');
  }, AUTH_TIMEOUT_MS);

  function startShell() {
    term = pty.spawn(SHELL_CMD, [], {
      name: 'xterm-256color',
      cols: 80,
      rows: 24,
      cwd: process.env.HOME,
      env: shellEnv(),
    });

    term.onData((data) => {
      if (ws.readyState === WebSocket.OPEN) {
        ws.send(data);
      }
    });

    term.onExit(() => {
      if (ws.readyState === WebSocket.OPEN) ws.close();
    });

    // Harmless escape sequence the client treats as "authenticated".
    ws.send('\x1b[0m');
  }

  ws.on('message', (raw) => {
    let msg;
    try {
      msg = JSON.parse(raw);
    } catch {
      return;
    }

    if (!term) {
      if (msg.type === 'auth' && typeof msg.token === 'string' && tokenMatches(msg.token)) {
        clearTimeout(authTimer);
        startShell();
      } else {
        clearTimeout(authTimer);
        ws.close(4401, 'unauthorized');
      }
      return;
    }

    if (msg.type === 'input' && typeof msg.data === 'string') {
      term.write(msg.data);
    } else if (msg.type === 'resize') {
      const cols = Math.max(1, Math.min(500, parseInt(msg.cols, 10) || 80));
      const rows = Math.max(1, Math.min(500, parseInt(msg.rows, 10) || 24));
      term.resize(cols, rows);
    }
  });

  function cleanup() {
    clearTimeout(authTimer);
    if (term) term.kill();
  }

  ws.on('close', cleanup);
  ws.on('error', cleanup);
});

server.listen(PORT, () => {
  console.log(`Bat Terminal listening on http://localhost:${PORT}`);
});
