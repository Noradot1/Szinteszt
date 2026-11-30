import colorsys


def vn_rgb_to_hex(r, g, b):
    r_int = int(r)
    g_int = int(g)
    b_int = int(b)
    return f"#{r_int:02X}{g_int:02X}{b_int:02X}"


def vn_szin_adatok(r, g, b):
    rn = int(r) / 255.0
    gn = int(g) / 255.0
    bn = int(b) / 255.0

    h, s, v = colorsys.rgb_to_hsv(rn, gn, bn)
    _, l, _ = colorsys.rgb_to_hls(rn, gn, bn)
    kr, kg, kb = colorsys.hsv_to_rgb((h + 0.5) % 1.0, s, v)

    hex_kod = vn_rgb_to_hex(r, g, b)
    komplementer_hex = vn_rgb_to_hex(kr * 255, kg * 255, kb * 255)

    return {
        "hex": hex_kod,
        "komplementer": komplementer_hex,
        "hsv": f"H: {round(h * 360)}°  S: {round(s * 100)}%  V: {round(v * 100)}%",
        "lightness": f"{round(l * 100)}%",
    }