"""Decode the ads of Jacinto (La Correspondencia de España, 22 and 24 September 1891).
Two digits are one letter. Input: 22 September as printed, 24 September from the digitised text, uncorrected. "?" = pair not in the key.
Then eight ads of El Liberal, 1908 to 1909, as printed."""
import re
KEY = {11:'j',12:'h',13:'l',14:'i',16:'s',17:'n',18:'a',19:'r',20:'m',21:'g',22:'q',23:'z',24:'b',25:'p',26:'v',27:'o',28:'ll',
       29:'c',30:'t',31:'y',32:'d',33:'f',34:'e',35:'u',36:'ñ'}  # 23 was only learned from the ad of 24 September
ADS = {
 "22 Sept 1891, long": "2035-291227-3034-22351434-1927-3416-302731-203531-30191416-3034-251927-29351918-172716-263418-202716-25192717-3027-183517-223534-1727-201819-291234-2914-261413-182935-3234-292717-211934-1627-321817-3227-1927-323427-16-26142114-1318173227-1727-3034-1614-211817-121816-3018-2527-323419-1218-24131819-172716-1727-141934-2518-163427-1714-34163035-3318-28342118-1934-29351817-3227-3034-32141134",
 "22 Sept 1891, second part": "18131816-173534-2634-32341318-20183618-1718-3035-18202719-3416-2014-26143218",
 "22 Sept 1891, 'today, Sunday'": "122731-3227201417-2127-29193414-3034173419-1318-291819-3018-303419-29341918-25341927-17183218-1727-3034-2713-2614-323416-3234-2014",
 "24 Sept 1891, set aside before solving": "2834-2118-3227-24143417-20188618-1718-323416-3234-131816-32143423-31-2034-321418-34162634-19181934-2434173214-3018-16341816",
}
VOWELS = {'1':'u','2':'o','3':'i','4':'e','5':'a'}
MORE = dict(VOWELS, **{'6':'c','7':'r','8':'l','9':'m'})  # only in the ad of 23 August 1909; learned from that one ad
# coded lines as printed; a hyphen at the end of a line joins two halves of a word
LIBERAL = {
 "1908-05-21": [
  "Adiv. im d4 r3c5 raibar 5",
  "q134r2t4; p5s42 s3 p2r p4n1l-",
  "t3m5 erí adiugesno sáv t4 s3 3,",
  "L is p2r oigelóc la 3r4."
 ],
 "1908-05-22": [
  "Oigeloc la iuf; etsivutse d2n-",
  "d4; s4r35 n2t4 t4; oñin ut 5",
  "d4s-p4d3r 5 b5lc2n la s5ldr35s",
  "cr43 p2rq14 sam m3n1t2s ec-",
  "niuq 4sp4-r5nd2 ovutse."
 ],
 "1908-07-18": [
  "C5r3ñ2 m3 se q14 3nm4ns2 ol",
  "d4 dadiruges al t4n 3, m32",
  "c2r5z2n, m1ch2 etadiuc ;n5d5",
  "se on q14 rebas p1d34r5 y2",
  "is ¡; otisecen oy q14 d3v3n5",
  "adiv ase c2ns4rv4 et p2rq14",
  "écer, dulas ut rop D32s 5 idep",
  "aiselgi ut ne? aneub 4st5b5s",
  "on s3 reyaetna 5s2m5st4 et",
  "p2rq14, 2.ª 5 sam 5 c53d5 p.",
  "rev la 3mpr4s32n al p3g1-",
  "r4t4."
 ],
 "1908-08-08": [
  "D4l3r32 noc oroda t4, 4sp4r5",
  "em n2ch4 q14, d4s4sp4r5d2",
  "4st23; sojel d4 olos v34nd2t4",
  "d35s 3 2tr2s p5s4n q14 q134r2",
  "n2, 5nt4s c2m2 q134r5s em q14",
  "l5b32s sut d4 23r, odunema",
  "m13 v4rt4 n4c4s3t2, S v4s",
  "D2m3ng2 p14d4s s3, f3s3c5 q14",
  "m2r5l sam se 4nf4rm4d5d im,",
  "litúni oerc ol orep m4d3c5m4-",
  "nt2 1n ramot 5 h23 4mp4z5d2",
  "h4; tr3st4 m13 3 olam yotse;",
  "4st2 p2n4r 3 etrev p2r otnavel",
  "em olos, amac ne item m4",
  "c2m4r nis, ll4g14 c15nt2 ne."
 ],
 "1908-09-04": [
  "¡Olasneip! adiv n14str5 adot",
  "d4 f4l3c3d5d al f14r5 q13z5",
  "q14 ol d4str13r 3nc2mpr4ns3-",
  "bl4 noicanimreted 1n5, 5l4gr-",
  "35 al d4v2lv4rn2s p14d4, aun",
  "adiv t1y5 p5l5br5 1n5; omref-",
  "ne 3 d4s4sp4r5d2 t5rd4 al osap",
  "reya; S 4n q14d4 v le q14",
  "q134r2 yoh."
 ],
 "1908-12-28": [
  "S de H ut t3 nis v3v3r p14d4",
  "on; 5nt4s c2m2 q14r4s m4 q14",
  "soibal sut d4 23r d4s42, h5bl5r",
  "d4 t34mp2 sam renet arap m5-",
  "ñ5n5 al rop S 5 h23 f14r5s q14",
  "d4s45r35 q14 se isa v4rt4 nis",
  "t34mp2 t5nt2 rasap p14d2 on."
 ],
 "1909-01-20": [
  "ellac al d4 oidem",
  "ne 3 anera noc sache al, 12 sal",
  "5 echon 4st5 r4c2j4r4 q14",
  "asap",
  "t4 q14 s5b4r s3n m5s d35 1n",
  "4sp4r5r."
 ],
 "1909-08-23": [
  "27t2 2g758; 2s3v5 4ts4 s5p4s",
  "4s1p 72p 3s 2n 485s. 571628,",
  "287364d; 839 s2s4b."
 ]
}

def jacinto(text):
    pairs = [g[i:i+2] for g in re.sub(r'[^\d-]', '', text).split('-') for i in range(0, len(g), 2)]
    return ''.join(KEY.get(int(p), '?') for p in pairs)

def liberal(date, lines):
    """The last word comes first, digits are letters. Some words are also reversed: those are shown with their mirror image."""
    words = re.findall(r'[A-Za-zÁÉÍÓÚÑáéíóúñ0-9]+', ' '.join(lines).replace('- ', '').replace('-', ''))
    key = MORE if date == '1909-08-23' else VOWELS
    if date != '1909-08-23': words = words[::-1]
    out = []
    for w in words:
        x = ''.join(key.get(c, c) for c in w)
        out.append(x if len(x) < 2 or x == x[::-1] else x + '|' + x[::-1])
    return ' '.join(out)

if __name__ == '__main__':
    for name, text in ADS.items():
        print(name + ':', jacinto(text), '\n')
    for date, lines in LIBERAL.items():
        print(date + ':', liberal(date, lines), '\n')
