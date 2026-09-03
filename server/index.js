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

  if (!tokenMatches(url.searchParams.get('token'))) {
    socket.write('HTTP/1.1 401 Unauthorized\r\n\r\n');
    socket.destroy();
    return;
  }

  wss.handleUpgrade(req, socket, head, (ws) => {
    wss.emit('connection', ws, req);
  });
});

wss.on('connection', (ws) => {
  const term = pty.spawn(SHELL_CMD, [], {
    name: 'xterm-256color',
    cols: 80,
    rows: 24,
    cwd: process.env.HOME,
    env: process.env,
  });

  term.onData((data) => {
    if (ws.readyState === WebSocket.OPEN) {
      ws.send(data);
    }
  });

  term.onExit(() => {
    if (ws.readyState === WebSocket.OPEN) ws.close();
  });

  ws.on('message', (raw) => {
    let msg;
    try {
      msg = JSON.parse(raw);
    } catch {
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

  ws.on('close', () => {
    term.kill();
  });

  ws.on('error', () => {
    term.kill();
  });
});

server.listen(PORT, () => {
  console.log(`Bat Terminal listening on http://localhost:${PORT}`);
});
