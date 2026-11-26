#!/data/data/com.termux/files/usr/bin/sh
# Deja el portal listo en la tablet (Termux). Se corre una sola vez, desde la carpeta del repo:
#   sh portal/termux.sh
set -e
cd "$(dirname "$0")/.."
REPO="$(pwd)"

echo "tablet" > .device
git config user.name >/dev/null 2>&1 || git config user.name "Ignacio Quintana"
git config user.email >/dev/null 2>&1 || git config user.email "ignacio.agustin.quintana@mi.unc.edu.ar"
git config pull.rebase true

# Comando "estudiar": sincroniza si hay internet y abre el portal en Chrome
BIN="$PREFIX/bin/estudiar"
cat > "$BIN" <<EOS
#!/data/data/com.termux/files/usr/bin/sh
cd "$REPO"
termux-wake-lock 2>/dev/null || true
echo "Trayendo lo nuevo del repo..."
node portal/sync.mjs || echo "(sin sincronizar: seguís con lo que hay en la tablet)"
node portal/server.mjs
EOS
chmod +x "$BIN"

# Atajo para el widget de Termux (app Termux:Widget, opcional)
mkdir -p "$HOME/.shortcuts"
cp "$BIN" "$HOME/.shortcuts/Estudiar Fisica"
chmod +x "$HOME/.shortcuts/Estudiar Fisica"

echo ""
echo "Listo. Para estudiar, abrí Termux y escribí:  estudiar"
echo "Se abre Chrome con el portal. Cuando termines, tocá Sincronizar en el portal (o Ctrl+C y estudiar de nuevo)."
