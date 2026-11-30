import re
BASE='https://rgwebd.github.io/outdoorkitchensbydesign-demo/'
NAME='Outdoor Kitchens by Design'; LEGAL='Outdoor Kitchens by Design, Inc.'
PHONE='(904) 264-2270'; TEL='+19042642270'
MARK_PHONE='(904) 993-1002'; MARK_TEL='+19049931002'
EMAIL='markallen@OutdoorKitchensByDesign.com'
STREET='688 Kingsley Ave, Suite B'; CITY='Orange Park'; REGION='FL'; ZIP='32073'
ADDR=f'688 Kingsley Ave B, Orange Park, FL 32073'
LAT,LNG=30.1653719,-81.7092947
GMAPS='https://maps.app.goo.gl/LWo8oDSGF6PX5ruX8'
FB='https://www.facebook.com/Outdoor-Kitchens-By-Design-154251434631430/'
RATING='4.6'; RCOUNT=25
HOURS=[('Monday','9:00 AM','5:30 PM'),('Tuesday','9:00 AM','5:30 PM'),('Wednesday','9:00 AM','5:30 PM'),('Thursday','9:00 AM','5:30 PM'),('Friday','9:00 AM','5:30 PM'),('Saturday','10:00 AM','2:00 PM'),('Sunday',None,None)]
# JS hours: day index 0=Sun
HOURS_JS='{0:null,1:[540,1050],2:[540,1050],3:[540,1050],4:[540,1050],5:[540,1050],6:[600,840]}'
AREA=['Jacksonville','Ponte Vedra','Orange Park','Fleming Island','Middleburg','St. Augustine']

STYLES=[
 ('coastal','Key West Coastal','Breezy and bright: painted siding, glass tile and colors pulled from the water.','099',{'counter':'Level 1 Granite','finish':'Hardie Trim Board & Lap Siding'}),
 ('rustic','Rustic','Warm and grounded: stacked stone, wood tones and earthy granite.','040',{'counter':'Leathered Granite','finish':'Stacked Stone'}),
 ('contemporary','Contemporary','Clean lines and crisp contrast, built for everyday entertaining.','033',{'counter':'Polished Granite','finish':'Hardie Shiplap'}),
 ('mediterranean','Mediterranean','Stucco, warm color and old-world character under the palms.','113',{'counter':'Sandstone','finish':'Stucco'}),
 ('modern','Modern','Bold, dark and architectural with large-format surfaces.','125',{'counter':'Polished Granite','finish':'Travertine / Porcelain'}),
]
SIGNATURE=['Level 1 Granite Countertop','Hardie Trim Board & Lap Siding or Stucco Exterior Cabinet Finish','6\u201d Glass Tile Backsplash','Gas Safety Vents']
OPTIONS=['Upgrade to Higher Level Granite Counter Tops (Polished or Leathered)','Sandstone Counter Tops','Stacked Stone or Panel Stone Exterior Walls','Travertine/Porcelain Exterior Walls','Hardie Shiplap Finish Exterior Walls','LED Under Counter Lighting','Custom Wall Mounted Hood Systems','Matching Outdoor Gas or Wood Burning Fire Pits/ Fire Tables','Custom Built Wood Burning Isokern Fireplaces and Gas Fireplaces','Custom Built Electric Fireplace Walls (for covered lanais)']

BRANDS=[
 ('lion','Lion Premium Grills','logo-lion.png',None,['L75000 & L90000 grills','Single & double side burners','Searing burner','Griddle','Doors & drawers','4.5 cu. ft. refrigerator & refrigerator frame','Ice chest','30\u201d bar center','Bar faucet & sink','Canvas covers','Grill cart','Umbrella','Bottle opener']),
 ('blaze','Blaze','',"prod-blaze.webp",['Premium LTE 32\u201d & 40\u201d grills','Premium LTE 30\u201d griddle','Built-in pizza oven','Premium LTE double side burner','Premium LTE power burner','Pro LUX 34\u201d & 44\u201d','Pro LUX power burner','Prelude 25\u201d & 32\u201d grills','20\u201d kamado smoker','Drop-in single side burner','3.2 cu. ft. slim fridge','5.5 cu. ft. under-counter fridge','30\u201d beverage center','50 lbs. stainless ice maker','36\u201d 1000 CFM & 42\u201d 2000 CFM hoods','Access doors: 18\u201d, 21\u201d vertical; 28\u201d horizontal','Double doors: 25\u201d, 32\u201d, 40\u201d','Drawers: 16\u201d double, 16\u201d triple, 30\u201d three-drawer','32\u201d two-drawer & 39\u201d three-drawer combos']),
 ('summerset','Summerset Professional Grills','logo-summerset.png','prod-summerset.webp',['Sizzler Pro 32\u201d & 40\u201d grills','Sizzler Pro 30\u201d griddle','Built-in pizza oven','Alturi 30\u201d, 36\u201d & 42\u201d grills','Sizzler 26\u201d, 32\u201d & 40\u201d grills','TRL 32\u201d, 38\u201d & TRL Deluxe 44\u201d grills','Power burners: Alturi, Sizzler Pro, TRL','Side burners: drop-in single, Sizzler double, infrared, Sizzler Pro double, TRL double, Alturi double & infrared','36\u201d warming drawer','33\u201d two-drawer, two-drawer tank & three-drawer combos','33\u201d & 45\u201d double doors','27\u201d vertical access door','Rollout trash w/ soft close','Double drawer (with or without paper towel holder)','30\u201d beverage center','15\u201d glass & stainless door fridges','5.3 cu. ft. under-counter fridge','Single & dual tap kegerators','50 lb. ice maker']),
 ('evo','Evo Flat Top Grills','logo-evo.png','prod-evo.webp',['Affinity 30G flat top grill','Affinity 25G flat top grill','Affinity 30G open cart','Affinity 30G closed full stainless cart']),
 ('fire-magic','Fire Magic','logo-fire-magic.png','prod-fire-magic.webp',['Aurora 24\u201d, 30\u201d & 36\u201d grills','46\u201d Aurora/charcoal combo','Echelon Diamond 30\u201d, 36\u201d & 48\u201d grills','Echelon Diamond pizza oven','Echelon Diamond 30\u201d griddle','Legacy 24\u201d grill','Choice 24\u201d, 30\u201d & 36\u201d grills','Side burners: drop-in single, Choice single & double, Aurora double, Echelon Diamond single, double & infrared','Power burners: Classic stainless & cast iron, Aurora stainless & cast iron, Echelon Diamond stainless','Select & Premium 30\u201d warming drawers','4.0 & 5.1 cu. ft. under-counter fridges']),
 ('delta-heat','Delta Heat','','prod-delta-heat.webp',['32\u201d grill (white, black or stainless control panel)','38\u201d grill (white or black control panel)','32\u201d griddle (white or black control panel)','Built-in pizza oven','Drop-in side burner','Double side burner (stainless, white or black panel)','Power burner (white or black panel)','4.1 cu. ft. fridge']),
 ('hestan','Hestan','','prod-hestan.webp',['Aspire 30\u201d, 36\u201d & 42\u201d grills','Hestan 30\u201d, 36\u201d & 42\u201d grills','36\u201d grill in signature colors: Bora Bora, Citra, Froth, Grove, Lush, Pacific Fog, Prince, Sol, Tin Roof','Built-in pizza oven','Power burner','Single & double side burners (Aspire and Hestan)','5.0, 5.2 & 5.6 cu. ft. under-counter fridges','5.0 cu. ft. glass door fridge']),
 ('twin-eagles','Twin Eagles','','prod-twin-eagles.webp',['42\u201d & 54\u201d grills','Eagle One 42\u201d & 54\u201d grills','30\u201d griddle','30\u201d griddle/side burner combo','Power burner']),
 ('broilmaster','Broilmaster','','prod-broilmaster.webp',['32\u201d & 40\u201d grills','32\u201d & 40\u201d cart models','Double side burner','Blue flame single side burner','Drop-in & infrared single side burners','Power burner','17\u201d & 24\u201d vertical doors','34\u201d & 42\u201d double doors','18\u201d triple drawer, 20\u201d double drawer, 20\u201d tank drawer','34\u201d combo & 42\u201d triple drawer combo','Trash drawer']),
 ('saffire','Saffire Grill & Smoker','logo-saffire.png','prod-saffire.webp',['Extra-large ceramic smoker (blue or black)','Extra-large ceramic smoker cart model (blue)','Large ceramic smoker cart model (black)','Medium ceramic smoker (black)','Small countertop ceramic smoker (blue)']),
 ('primo','Primo Ceramic Smokers','','prod-primo.webp',['Oval 400 extra-large ceramic smoker','Oval 400 XL Jack Daniel\u2019s Edition','Oval 300 large ceramic smoker','Oval 200 Jr ceramic smoker','Oval 400 grates & accessories']),
 ('everdure','Everdure Kiln Pizza Ovens','','prod-everdure-kiln.webp',['Kiln R Series countertop gas pizza ovens','Terracotta, Graphite and Stone finishes','Two-burner models','Freestanding or installed in your outdoor kitchen']),
 ('aog','AOG American Outdoor Grill','logo-aog.png',None,[]),
]

def _reviews():
    out=[]
    for l in open('/workspace/site9/source/notes-google.md'):
        m=re.match(r'(\d+)\. (.+?) – (\d)★ – (.+?): "(.*)"',l.strip())
        if m:
            t=m.group(5); t=t.replace('**5 Stars – Outstanding Quality and Service!** ','')
            t=re.sub(r'"\s*\(\+\d+ photos?\)$','',t)
            out.append(dict(n=int(m.group(1)),name=m.group(2),stars=int(m.group(3)),age=m.group(4),text=t,title=('5 Stars – Outstanding Quality and Service!' if m.group(2)=='Ellee' else '')))
    return out
REVIEWS=_reviews()
DUP_ON_SITE={'chrishuber71','Tom','RJ','Natohya'}
TESTIMONIALS=[
 ('WE LOVE OUR NEW KITCHEN!','Mark and his team were incredible. They started the project even earlier than promised and finished on time. I truly appreciate when any kind of contractors have their crews on site when promised without excuses. Mark was always immediately responsive with any questions we had about our project. If you are considering adding an outdoor kitchen, I highly recommend Outdoor Kitchens by Design. WE LOVE OUR NEW KITCHEN!! Thank you Mark!','C.T.'),
 ('Fair prices and follow-up',"Outdoor Kitchens By Design built our outdoor kitchen many years ago, and they recently completed yet another project at our new home. You will deal directly with the owner, not some salesman - and he will be involved throughout the project. Their level of professionalism and attention to detail is not something I've seen from too many contractors. Many of our friends and neighbors have also dealt with Mark, and everyone has been very happy with their work, fair prices and follow-up. If you're considering an outdoor kitchen, bar or other projects - definitely give them a call!",'R.B.'),
 ('He does more than just outdoor kitchens!','Used them for my outdoor kitchen and backyard design. They did my pavers and built my kitchen from scratch. I wanted a heavier frame and cleaner inside. He does more than just outdoor kitchens! He is really nice and professional and did a great job. We will use him again for another project. Very trustworthy and I have referred him to multiple people!','N.M.'),
 ('This was by far the easiest project we have taken on.','My wife and I put in an outdoor kitchen in November. It turned out great! We tell all our friends this was by far the easiest project we have taken on. Mark kept us abreast of the status of the project frequently. I don\'t ever remember having to call him, he always kept us informed. He is a fantastic communicator. Made it very doable and easy. Never had any "surprises" because Mark was always on top of things. Would highly recommend this company for anyone who is looking for a custom outdoor kitchen that they can be proud of.','T.L.'),
 ('Top notch, dependable work!','Top notch, dependable work! My backyard is now the envy of all my neighbors. Mark handled everything from the outdoor kitchen and patio design, plans, permits, drainage, and quality work. Super impressed how nice my project came out. Thank you for your expedient and affordable work. Highly recommended.','C.H.'),
 ('Would recommend Mark Allen and Outdoor Kitchens by Design to anyone','My wife and I had the good fortune to meet Mark Allen from Outdoor Kitchens by Design as we traveled around Orange Park with only a very basic idea of what we might want in an outdoor kitchen. The showroom provided a great starting point, and Mark\u2019s enthusiastic and knowledgeable but low-key manner assured us that every step of our design and construction would be carefully planned and appropriate to our goals and finances. We eventually added a large patio of pavers with a covered kitchen with sink, refrigerator, ice chest, large Lion gas grill, Saffire smoker, and an entertainment wall with shelving, television, and electric fireplace. To top it all off, we added a Softub spa and a fire pit area. Mark was prompt and straightforward in all of his communications with us, and his building crew did wonderful work. During the process my family was dealing with a serious medical issue requiring daily travel and treatments, but all involved were helpful and considerate in making the project not a great burden but a healthy distraction during those trying times. Having enjoyed the completed project for several months now, we could not be happier or more satisfied. The specific choices in product offered, whether general construction or specific items like grills and hot tub are excellent, and Mark in many cases offered premium product at great pricing, allowing home owner investment to yield maximum results. Without a doubt we would recommend Mark Allen and Outdoor Kitchens by Design to anyone hoping to enhance the quality of their homes and lifestyles as we did.','Doug & Angie L.'),
]
FAQ=[
 ('Are your outdoor kitchens custom built?','Yes. Our custom outdoor kitchens are thoughtfully and functionally designed and built on-site to match your home\u2019s d\u00e9cor. We also offer pre-fab outdoor kitchens.'),
 ('Where is your showroom and when is it open?',f'Our Orange Park showroom and design center is at {ADDR}. Hours: Monday to Friday 9:00 AM to 5:30 PM, Saturday 10:00 AM to 2:00 PM, closed Sunday. Call {PHONE}.'),
 ('What areas do you serve?','Jacksonville, Ponte Vedra, Orange Park, Fleming Island, Middleburg and St. Augustine.'),
 ('How does the design process work?','It starts with an in-home consultation, where we look at your space, ask the right questions and talk through features and budget. Your second appointment is a visit to our showroom and design center to see and touch a variety of outdoor kitchens and view the equipment options.'),
 ('What else do you build besides kitchens?','Outdoor fireplaces, fire pits and fire tables, pergolas, paver patios, custom-built pool cabanas and screened room enclosures, as well as complete backyard designs.'),
 ('Which grill and appliance brands do you carry?','Lion, Blaze, Summerset, Evo, Fire Magic, Delta Heat, Hestan, Twin Eagles, Broilmaster, Saffire, Primo and Everdure Kiln pizza ovens, plus AOG (American Outdoor Grill).'),
 ('Do you work with home builders and pool designers?','Yes. We work with many top custom builders and pool designers. If you\u2019re building, remodeling or adding a pool, ask for us by name.'),
 ('Do you deliver and install grills?','Yes. Delivery, assembly and installation are offered. We accept credit and debit cards.'),
]
