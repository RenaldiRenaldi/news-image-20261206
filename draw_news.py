from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 242, 231)
INK = (20, 23, 22)
RED = (190, 43, 39)
MUTED = (103, 99, 87)
EARTH = (160, 105, 66)
GOLD = (207, 151, 74)
FONT_DIR = Path('/usr/share/fonts/truetype/dejavu')
FONT_BOLD = str(FONT_DIR / 'DejaVuSans-Bold.ttf')
FONT_REG = str(FONT_DIR / 'DejaVuSans.ttf')

def font(size, bold=True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)

def centered(draw, xy, text, fnt, fill):
    draw.text(xy, text, font=fnt, fill=fill, anchor='mm')

def fitted_font(draw, text, max_width, size, min_size=16):
    while size > min_size and draw.textbbox((0, 0), text, font=font(size))[2] > max_width:
        size -= 1
    return font(size)

def mine_scene(draw):
    # An open-pit mine, not a depiction of the Saturday attack.
    draw.rectangle((584, 224, 952, 550), fill=(232, 218, 188))
    draw.polygon([(584,461),(632,352),(694,376),(765,277),(818,331),(883,248),(952,332),(952,550),(584,550)], fill=(194,151,98))
    draw.polygon([(584,497),(657,397),(712,419),(784,327),(850,377),(916,298),(952,339),(952,550),(584,550)], fill=(176,126,76))
    draw.polygon([(635,422),(699,359),(827,348),(920,412),(900,499),(694,518)], fill=(55,49,40), outline=INK, width=4)
    draw.polygon([(663,423),(715,376),(825,368),(889,414),(868,480),(704,495)], fill=GOLD, outline=(89,62,39), width=4)
    draw.polygon([(690,423),(731,392),(818,386),(860,416),(842,460),(713,476)], fill=EARTH, outline=(88,59,40), width=4)
    draw.polygon([(719,423),(748,402),(811,398),(835,420),(819,447),(729,457)], fill=(119,72,47), outline=(77,53,39), width=3)
    draw.polygon([(748,423),(765,412),(800,410),(814,423),(803,438),(754,440)], fill=(69,57,46))
    draw.line([(925,498),(887,489),(862,474),(844,460)], fill=(244,229,195), width=13, joint='curve')
    draw.line([(925,498),(887,489),(862,474),(844,460)], fill=(107,78,51), width=2, joint='curve')
    draw.rectangle((882,475,919,489), fill=INK)
    draw.polygon([(889,475),(900,466),(912,466),(918,475)], fill=(236,212,162), outline=INK)
    draw.ellipse((887,486,896,495), fill=INK)
    draw.ellipse((908,486,917,495), fill=INK)
    draw.text((604,529), 'OPEN-PIT COPPER + GOLD', font=font(17), fill=INK)

def draw_card(draw, x, y, w, h, location, headline, statistic, stat_size=23):
    draw.rounded_rectangle((x,y,x+w,y+h), radius=5, fill=(250,247,239), outline=INK, width=3)
    draw.rectangle((x,y,x+9,y+h), fill=RED)
    draw.text((x+24,y+16), location, font=font(19), fill=MUTED)
    line_y = y+55
    for line in headline:
        draw.text((x+24,line_y), line, font=fitted_font(draw, line, w-48, 29), fill=INK)
        line_y += 37
    draw.text((x+24,y+h-42), statistic, font=fitted_font(draw, statistic, w-48, stat_size), fill=RED)

def main():
    image = Image.new('RGB', (W,H), PAPER)
    d = ImageDraw.Draw(image)
    d.rectangle((40,29,55,44), fill=RED)
    d.text((68,25), 'WORLD / DAY FILE', font=font(19), fill=INK)
    d.text((984,25), '06', font=font(19), fill=RED, anchor='ra')
    d.line((40,53,984,53), fill=INK, width=2)
    d.text((40,64), 'SUNDAY 6 DECEMBER 2026', font=fitted_font(d, 'SUNDAY 6 DECEMBER 2026', 944, 62, 58), fill=INK)

    d.rounded_rectangle((40,145,984,575), radius=6, fill=(250,247,239), outline=INK, width=4)
    d.text((70,166), 'REKO DIQ / BALOCHISTAN', font=font(27), fill=INK)
    d.text((70,207), 'SIEGE ENDS SUNDAY', font=font(34), fill=INK)
    d.text((62,246), '8', font=font(223), fill=RED, stroke_width=1)
    d.text((250,300), 'HOSTAGES', font=fitted_font(d, 'HOSTAGES', 326, 59, 48), fill=INK)
    d.text((250,361), 'KILLED', font=font(51), fill=INK)
    d.text((72,511), 'ANNOUNCED SUNDAY', font=font(24), fill=RED)
    mine_scene(d)

    cy, ch, cw, gap = 598, 244, 304, 16
    draw_card(d,40,cy,cw,ch,'GAZA CITY',['ISRAEL KILLS','HAMAS MILITARY','CHIEF'],'5TH SINCE OCT 2023',21)
    draw_card(d,40+cw+gap,cy,cw,ch,'NEW YORK',["SCHUMER WON'T",'RUN IN 2028'],'“PASS THE TORCH”',24)
    draw_card(d,40+2*(cw+gap),cy,cw,ch,'JERUSALEM',['EISENKOT:','DEADLINE MIDNIGHT'],'STILL SHORT OF 61 SEATS',20)

    tape_y = 866
    d.rectangle((40,tape_y,984,tape_y+5), fill=RED)
    for i, place in enumerate(['BALOCHISTAN','GAZA CITY','NEW YORK','JERUSALEM']):
        sx = 40+i*236
        if i:
            d.line((sx,tape_y+19,sx,1008), fill=(156,148,130), width=2)
        centered(d,(sx+118,911),'06 DEC —',font(21),INK)
        centered(d,(sx+118,954),place,font(25),RED)

    image.save(Path(__file__).with_name('entry.png'), format='PNG', optimize=False, compress_level=9)

if __name__ == '__main__':
    main()
