(() => {
  const loginScreen = document.getElementById('login');
  const loginForm = document.getElementById('login-form');
  const tokenInput = document.getElementById('token-input');
  const loginError = document.getElementById('login-error');
  const termWrap = document.getElementById('term-wrap');
  const keybar = document.getElementById('keybar');

  const STORAGE_KEY = 'bat-terminal-token';

  let term = null;
  let fitAddon = null;
  let ws = null;
  let ctrlActive = false;
  let altActive = false;

  function keyToSequence(key) {
    switch (key) {
      case 'Escape': return '\x1b';
      case 'Tab': return '\t';
      case 'ArrowUp': return '\x1b[A';
      case 'ArrowDown': return '\x1b[B';
      case 'ArrowRight': return '\x1b[C';
      case 'ArrowLeft': return '\x1b[D';
      case 'Home': return '\x1b[H';
      case 'End': return '\x1b[F';
      case 'PageUp': return '\x1b[5~';
      case 'PageDown': return '\x1b[6~';
      default: return key;
    }
  }

  function sendResize() {
    if (ws && ws.readyState === WebSocket.OPEN && term) {
      ws.send(JSON.stringify({ type: 'resize', cols: term.cols, rows: term.rows }));
    }
  }

  function connect(token) {
    term = new Terminal({
      cursorBlink: true,
      fontSize: 14,
      fontFamily: 'Menlo, Consolas, monospace',
      theme: { background: '#0b0d12', foreground: '#e6e6e6' },
      scrollback: 5000,
    });
    fitAddon = new FitAddon.FitAddon();
    term.loadAddon(fitAddon);
    term.loadAddon(new WebLinksAddon.WebLinksAddon());
    term.open(document.getElementById('terminal'));
    fitAddon.fit();

    const proto = location.protocol === 'https:' ? 'wss' : 'ws';
    ws = new WebSocket(`${proto}://${location.host}/ws`);
    let authed = false;

    ws.addEventListener('open', () => {
      ws.send(JSON.stringify({ type: 'auth', token }));
    });

    ws.addEventListener('message', (ev) => {
      if (!authed) {
        // First message from the server means the token was accepted.
        authed = true;
        loginScreen.classList.add('hidden');
        termWrap.classList.remove('hidden');
        fitAddon.fit();
        sendResize();
        term.focus();
        try {
          localStorage.setItem(STORAGE_KEY, token);
        } catch {
          // localStorage unavailable (private mode) — not fatal
        }
      }
      term.write(ev.data);
    });

    ws.addEventListener('close', () => {
      if (!authed) {
        loginError.textContent = 'Connection failed. Check your token and try again.';
        return;
      }
      term.write('\r\n\x1b[31m[connection closed]\x1b[0m\r\n');
    });

    ws.addEventListener('error', () => {
      if (termWrap.classList.contains('hidden')) {
        loginError.textContent = 'Connection failed. Check your token and try again.';
      }
    });

    term.onData((data) => {
      if (ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({ type: 'input', data }));
      }
    });

    window.addEventListener('resize', () => {
      fitAddon.fit();
      sendResize();
    });

    window.addEventListener('orientationchange', () => {
      setTimeout(() => {
        fitAddon.fit();
        sendResize();
      }, 300);
    });
  }

  loginForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const token = tokenInput.value.trim();
    if (!token) return;
    loginError.textContent = '';
    connect(token);
  });

  try {
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved) tokenInput.value = saved;
  } catch {
    // ignore
  }

  keybar.addEventListener('click', (e) => {
    const btn = e.target.closest('button');
    if (!btn || !term || !ws) return;

    if (btn.dataset.toggle === 'ctrl') {
      ctrlActive = !ctrlActive;
      btn.classList.toggle('active', ctrlActive);
      return;
    }
    if (btn.dataset.toggle === 'alt') {
      altActive = !altActive;
      btn.classList.toggle('active', altActive);
      return;
    }

    const key = btn.dataset.key;
    let seq = keyToSequence(key);

    if (ctrlActive && key.length === 1) {
      const code = key.toUpperCase().charCodeAt(0) - 64;
      if (code >= 0 && code < 32) seq = String.fromCharCode(code);
      ctrlActive = false;
      keybar.querySelector('[data-toggle="ctrl"]').classList.remove('active');
    }
    if (altActive) {
      seq = '\x1b' + seq;
      altActive = false;
      keybar.querySelector('[data-toggle="alt"]').classList.remove('active');
    }

    if (ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify({ type: 'input', data: seq }));
    }
    term.focus();
  });
})();
