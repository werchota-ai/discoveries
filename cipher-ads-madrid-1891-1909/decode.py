"""Decode the ads of Jacinto (La Correspondencia de España, 22 and 24 September 1891).
Two digits are one letter. Input: the digitised text, uncorrected. "?" = pair not in the key."""
import re
KEY = {11:'j',12:'h',13:'l',14:'i',16:'s',17:'n',18:'a',19:'r',20:'m',21:'g',22:'q',23:'z',24:'b',25:'p',26:'v',27:'o',28:'ll',
       29:'c',30:'t',31:'y',32:'d',33:'f',34:'e',35:'u',36:'ñ'}  # 23 was only learned from the ad of 24 September
ADS = {
 "22 Sept 1891, long": "2035-291227-3034-22351434-1927-3416-302731-203531-30191416-3034-251927-29361918-172716-263418202716-25192717-3027-183517-2235341727-201819-291234-2914-261413182936-3234-292717-211934-1627321817-3227-1927-323427-1626142114-1318173227-1727-3034-1614211817-121816-3018-2527-323419-1218-24131819-172716-1727-141934-2518163427-1714-34163035-3318-283421181934-29351817-3227-3034-32141134",
 "22 Sept 1891, second part": "18131816-173634-2634-32341818-20183618-1718-3035-18202719-3416-2014-2614321",
 "22 Sept 1891, 'today, Sunday'": "122731-3227201417-2127-29193414-3034173419-1318-291819-3018-30341929341918-26341927-17183218-1727-3031-2713-2614-323416-3234-2014",
 "24 Sept 1891, set aside before solving": "2834-2118-3227-24143417-20188618-1718-323416-3234-131816-32143423-31-2034-321418-34162634-19181934-2434173214-3018-16341816",
}
VOWELS = {'1':'u','2':'o','3':'i','4':'e','5':'a'}

def jacinto(text):
    pairs = [g[i:i+2] for g in re.sub(r'[^\d-]', '', text).split('-') for i in range(0, len(g), 2)]
    return ''.join(KEY.get(int(p), '?') for p in pairs)

def liberal(text):
    """El Liberal 1908 to 1909: turn the line round, digits are vowels. Words still reversed must be read backwards."""
    return ' '.join(''.join(VOWELS.get(c, c) for c in w) for w in reversed(text.split()))

for name, text in ADS.items():
    print(name + ':', jacinto(text))
print('8 Aug 1908:', liberal('tr3st4 m13 3 olam yotse'), ' (yotse = estoy, olam = malo)')
