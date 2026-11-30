import tkinter as tk
from vn_szin import vn_szin_adatok


class VNSzinkeveroApp:
    def __init__(self, ablak):
        self.ablak = ablak
        self.ablak.title("Szinkevero")
        self.ablak.geometry("420x360")

        self.r_var = tk.IntVar(value=120)
        self.g_var = tk.IntVar(value=180)
        self.b_var = tk.IntVar(value=220)

        self.minta_canvas = tk.Canvas(self.ablak, width=360, height=110, highlightthickness=1, highlightbackground="#333333")
        self.minta_canvas.pack(pady=12)

        self.r_scale = tk.Scale(self.ablak, label="Piros (R)", from_=0, to=255, orient=tk.HORIZONTAL, variable=self.r_var, command=self.frissit)
        self.r_scale.pack(fill=tk.X, padx=30)

        self.g_scale = tk.Scale(self.ablak, label="Zold (G)", from_=0, to=255, orient=tk.HORIZONTAL, variable=self.g_var, command=self.frissit)
        self.g_scale.pack(fill=tk.X, padx=30)

        self.b_scale = tk.Scale(self.ablak, label="Kek (B)", from_=0, to=255, orient=tk.HORIZONTAL, variable=self.b_var, command=self.frissit)
        self.b_scale.pack(fill=tk.X, padx=30)

        gomb_keret = tk.Frame(self.ablak)
        gomb_keret.pack(pady=8)

        self.alap_gomb = tk.Button(gomb_keret, text="Alaphelyzet", command=self.alaphelyzet)
        self.alap_gomb.pack(side=tk.LEFT, padx=5)

        self.komp_gomb = tk.Button(gomb_keret, text="Komplementer szin", command=self.komplementer_beallitas)
        self.komp_gomb.pack(side=tk.LEFT, padx=5)

        self.info_cimke = tk.Label(self.ablak, text="", justify=tk.LEFT)
        self.info_cimke.pack(pady=4)

        self.frissit()

    def frissit(self, _=None):
        r = self.r_var.get()
        g = self.g_var.get()
        b = self.b_var.get()
        adatok = vn_szin_adatok(r, g, b)

        self.minta_canvas.configure(bg=adatok["hex"])
        self.info_cimke.configure(
            text=f"HEX: {adatok['hex']}   |   Komplementer: {adatok['komplementer']}\n"
                 f"{adatok['hsv']}   |   Vilagossag: {adatok['lightness']}"
        )

    def alaphelyzet(self):
        self.r_var.set(120)
        self.g_var.set(180)
        self.b_var.set(220)
        self.frissit()

    def komplementer_beallitas(self):
        adatok = vn_szin_adatok(self.r_var.get(), self.g_var.get(), self.b_var.get())
        hex_kod = adatok["komplementer"]
        self.r_var.set(int(hex_kod[1:3], 16))
        self.g_var.set(int(hex_kod[3:5], 16))
        self.b_var.set(int(hex_kod[5:7], 16))
        self.frissit()


if __name__ == "__main__":
    root = tk.Tk()
    app = VNSzinkeveroApp(root)
    root.mainloop()