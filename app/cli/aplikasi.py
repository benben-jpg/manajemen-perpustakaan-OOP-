from app.cli.dasar import Terminal


class MenuCLI:
    def __init__(self, menu_masuk, buat_menu_admin, buat_menu_user, terminal=None):
        self._masuk = menu_masuk
        self._buat_admin = buat_menu_admin
        self._buat_user = buat_menu_user
        self._t = terminal or Terminal()

    def jalankan(self):
        try:
            while True:
                akun = self._masuk.jalankan()
                if akun is None:
                    break
                menu = self._buat_admin(akun) if akun.admin() else self._buat_user(akun)
                menu.jalankan()
                print(f"\nAnda telah keluar ({akun.username}).")
        except (KeyboardInterrupt, EOFError):
            print()
        print("Terima kasih. Semua perubahan sudah tersimpan di file CSV.")
