#16 season color palettes dicts and scoring alorithm to classify season
#Classifies user based on their answer and writs photo
SEASONS={
    "True Spring":{
        "description":"Warm, clear and fresh colors. Has golden undertone with vibrant and lively colors.",
        "best_colors":["#E8956D","#F4C842","#F4845F","#8BC34A","#40C9A2","#FFDAB9","#FF8C69","#C8E6C9","#FFB347","#FFF176"],
        "outfit_combinations":[["#E8956D","#8BC34A","#FFF176"],["#F4845F","#40C9A2","#FFDAB9"],["#FF8C69","#C8E6C9","#FFB347"]]
    },
    #Color description and hex codes for each season stored and can be acesssed with key value
    #Outfit combinations are in list of lists , so each has 3 colors
    "Light Spring":{
        "description":"Warm, and very light colors. Has delicate peachy tones with a soft golden glow ",
        "best_colors":["#FFD6C2","#FFF3C4","#D4EDDA","#C8E6F4","#FFB6C1","#FFDAB9","#E8F5E9","#FFF9C4","#FCE4EC","#E1F5FE"],
        "outfit_combinations":[["#FFD6C2","#D4EDDA","#FFF9C4"],["#FFB6C1","#C8E6F4","#FCE4EC"],["#FFDAB9","#E8F5E9","#E1F5FE"]]
    },
    "Bright Spring": {
        "description":"Warm and vivid colors.High contrast with clear, bold and energetic colours.",
        "best_colors":["#FF4500","#00CED1","#FF1493","#32CD32","#FF6600","#FFD700","#00BFFF","#FF69B4","#7CFC00","#FF8C00"],
        "outfit_combinations": [["#FF4500","#00CED1","#FFD700"],["#FF1493","#32CD32","#00BFFF"],["#FF6600","#7CFC00","#FF69B4"]]
    },
    "Warm Spring": {
        "description":"Intensely warm colors. Golden amber and peachy tones with terracotta warmth.",
        "best_colors": ["#E2725B","#D4A017","#C68642","#CC7722","#A0522D","#DEB887","#B8860B","#E59866","#CD853F","#D2691E"],
        "outfit_combinations": [["#E2725B","#D4A017","#DEB887"],["#C68642","#A0522D","#E59866"],["#CC7722","#B8860B","#CD853F"]]
    },
    "True Summer": {
        "description": "Cool, muted and medium depth.Has dusty rose and slate blue tones.",
        "best_colors":["#C17C8B","#6B8FA8","#9B7FA8","#4A7B8C","#B87A90","#7890A8","#A87090","#5A7A9A","#D4909A","#8898B8"],
        "outfit_combinations": [["#C17C8B","#6B8FA8","#9B7FA8"],["#B87A90","#4A7B8C","#8898B8"],["#A87090","#7890A8","#D4909A"]]
    },
    "Light Summer": {
        "description":"Cool and very pale. The lightest season with powder pastel tones.",
        "best_colors": ["#F2D0D8","#D0E8F5","#E8D8F0","#C8E8E8","#F5D8E8","#D8E0F2","#F0D8EC","#C8D8EC","#F8E8F0","#E0D0F0"],
        "outfit_combinations": [["#F2D0D8","#D0E8F5","#E8D8F0"],["#F5D8E8","#C8E8E8","#C8D8EC"],["#F0D8EC","#D8E0F2","#E0D0F0"]]
    },
    "Soft Summer": {
        "description":"Cool and muted colors. The softest season with greyed, blended tones.",
        "best_colors":["#A08888","#808898","#989090","#8890A0","#A89898","#909898","#B8A8A8","#989098","#A0A8A8","#B0A8B0"],
        "outfit_combinations": [["#A08888","#808898","#A0A8A8"],["#989090","#8890A0","#B0A8B0"],["#A89898","#909898","#B8A8A8"]]
    },
    "Cool Summer": {
        "description": "Strongly cool and clrar. Raspberry, purple and icy blue similarly to summer.",
        "best_colors": ["#C0306A","#7050A0","#4070B0","#D060A0","#5080C0","#9060B0","#B04080","#6090C8","#A050A0","#3060A8"],
        "outfit_combinations": [["#C0306A","#7050A0","#4070B0"],["#D060A0","#5080C0","#9060B0"],["#B04080","#6090C8","#A050A0"]]
    },
    "True Autumn": {
        "description":"Rich and warm colors. Golden and olive tones with earthy, natural depth.",
        "best_colors":["#B7410E","#808000","#CD853F","#8B6914","#A0522D","#6B8E23","#CC7722","#8B4513","#BDB76B","#C68642"],
        "outfit_combinations": [["#B7410E","#808000","#BDB76B"],["#CD853F","#6B8E23","#8B6914"],["#CC7722","#A0522D","#C68642"]]
    },
    "Deep Autumn": {
        "description": "Very rich and dark season. Deep warm tones with high contrast and depth.",
        "best_colors": ["#6B1A10","#8B0000","#3B5323","#7B3F00","#5C3317","#6B3A2A","#722F37","#4A3728","#556B2F","#704214"],
        "outfit_combinations": [["#6B1A10","#3B5323","#7B3F00"],["#8B0000","#556B2F","#4A3728"],["#722F37","#5C3317","#704214"]]
    },
    "Soft Autumn": {
        "description":"Warm and muted. Has soft earthy tones with medium contrast.",
        "best_colors": ["#C4A882","#A89070","#B8A878","#98A878","#C8A870","#B09070","#A8B888","#D4B890","#BE9B7B","#C0A068"],
        "outfit_combinations": [["#C4A882","#98A878","#D4B890"],["#A89070","#C8A870","#A8B888"],["#B09070","#B8A878","#BE9B7B"]]
    },
    "Warm Autumn": {
        "description": "Intensely warm colors. Orange and golden tones dominate with rich depth.",
        "best_colors":["#CC5500","#B8860B","#D2691E","#8B6914","#E07B39","#A0522D","#DAA520","#C68642","#FF6700","#CD7F32"],
        "outfit_combinations": [["#CC5500","#B8860B","#DAA520"],["#D2691E","#8B6914","#CD7F32"],["#E07B39","#A0522D","#C68642"]]
    },
    "True Winter": {
        "description":"Cool and high contrast colors. Tends to have sharp vivid colours with clear cool undertones.",
        "best_colors":["#0047AB","#CC0000","#FFFFFF","#008000","#9400D3","#FF007F","#00BFFF","#000080","#C8102E","#1A1A1A"],
        "outfit_combinations": [["#0047AB","#CC0000","#FFFFFF"],["#9400D3","#00BFFF","#1A1A1A"],["#FF007F","#008000","#000080"]]
    },
    "Deep Winter": {
        "description":"Dark, cool and rich. Very deep features with cool blue undertones.",
        "best_colors":["#00008B","#4B0082","#8B0000","#1B2A4A","#2F4F4F","#191970","#5D3954","#0D3349","#2C0F3A","#1C3A3A"],
        "outfit_combinations": [["#00008B","#8B0000","#2F4F4F"],["#4B0082","#1B2A4A","#5D3954"],["#191970","#0D3349","#1C3A3A"]]
    },
    "Bright Winter": {
        "description":"Cool and very clear. Has Icy and vivid colours with striking contrast.",
        "best_colors": ["#FF00FF","#00FFFF","#FF007F","#7B00D4","#00B7EB","#FF1493","#BF00FF","#FF69B4","#00FFEF","#E8F4FF"],
        "outfit_combinations": [["#FF00FF","#00FFFF","#E8F4FF"],["#FF007F","#7B00D4","#00B7EB"],["#FF1493","#BF00FF","#00FFEF"]]
    },
    "Cool Winter": {
        "description":"Purely cool colors. Blue and pink icy undertones.",
        "best_colors":["#E8E8F8","#9090B8","#7080A8","#B8A8C8","#A8B8D8","#C8A8D0","#D8C8E8","#8880A8","#C0B0D0","#6878A0"],
        "outfit_combinations": [["#E8E8F8","#7080A8","#C8A8D0"],["#9090B8","#A8B8D8","#D8C8E8"],["#B8A8C8","#8880A8","#6878A0"]]
    }

}

#Basic Definition of each season
WARM_SEASONS=["True Spring","Light Spring","Bright Spring","Warm Spring","True Autumn","Deep Autumn","Soft Autumn","Warm Autumn"]
COOL_SEASONS=["True Summer","Light Summer","Soft Summer","Cool Summer","True Winter","Deep Winter","Bright Winter","Cool Winter"]

def classify_season(answers, wrist_data=None):
    #takes answers as dict 
    #optionally gets wristdata with keys
    scores={} #initial score of 0
    for name in SEASONS:
        scores[name]=0
    #Undertone as important factor scoring from 4 to 5 depending on match with user answer and photo analysis
    undertone=answers.get("skin_undertone","neutral")
    if wrist_data:
        photo_undertone=wrist_data.get("undertone","Neutral").lower() 
        weight=5 if photo_undertone==undertone else 4
    else:
        weight=4
    #adds points 
    if undertone=="warm":
        for s in WARM_SEASONS:
            scores[s]+=weight
    elif undertone =="cool":
        for s in COOL_SEASONS:
            scores[s]+=weight
    else:
        for s in SEASONS:
            scores[s]+=1
    #skin depth has 3 points
    depth=answers.get("skin_depth","medium")
    light_seasons=["Light Spring","Light Summer","True Spring","True Summer","Soft Summer","Bright Spring","Cool Summer"]
    deep_seasons=["Deep Autumn","Deep Winter","True Autumn","True Winter","Warm Autumn","Cool Winter","Bright Winter"]
    if depth=="light":
        for s in light_seasons:
            scores[s]+=3
    elif depth=="deep":
        for s in deep_seasons:
            scores[s]+=3

    #contrast has 3 points     
    contrast=answers.get("contrast_level","medium")
    hight_contrast=["True Winter","Bright Winter","Deep Winter","Bright Spring","Deep Autumn","Cool Winter"]
    low_contrast = ["Light Spring","Light Summer","Soft Summer","Soft Autumn"]
    if contrast=="high":
        for s in hight_contrast:
            scores[s]+=3
    elif contrast=="low":
        for s in low_contrast:
            scores[s]+=3
    #skin clarity has 3 point
    clarity=answers.get("skin_clarity","muted")
    if clarity=="bright":
        for s in ["Bright Spring","Bright Winter","True Spring","True Winter"]:
            scores[s]+=3
    elif clarity=="muted":
        for s in ["Soft Summer","Soft Autumn","True Summer","True Autumn"]:
            scores[s]+=3
    #hair color has 1 point
    hair=answers.get("hair_color","medium_brown")
    hair_map={
        "blonde":["Light Spring","True Spring","Bright Spring"],
        "light_brown": ["True Spring", "Warm Spring","Light Summer","Soft Summer"],
        "medium_brown":["True Autumn","Soft Autumn","Warm Autumn","True Summer"],
        "dark_brown":["Deep Autumn", "True Winter","Deep Winter","True Autumn"],
        "black": ["True Winter","Deep Winter","Bright Winter","Cool Winter"],
        "red":["True Autumn","Warm Autumn","Warm Spring"],
        "auburn": ["True Autumn","Deep Autumn","Warm Autumn","Warm Spring"],
        "grey": ["Cool Summer","True Summer","Soft Summer"]
    }
    for s in hair_map.get(hair,[]):
        scores[s]+=1

    #eye color has 1 point
    eye=answers.get("eye_color","medium_brown")
    eye_map= {
        "light_blue":["True Summer","Light Summer", "Cool Summer","Cool Winter"],
        "light_grey": ["True Summer","Soft Summer","Light Summer"],
        "green": ["True Spring","Bright Spring","Soft Autumn","True Autumn"],
        "hazel":["True Autumn","Soft Autumn","Warm Autumn","Warm Spring"],
        "medium_brown":["True Autumn", "Soft Autumn","Soft Summer","True Summer"],
        "dark_brown":["Deep Autumn","True Winter","Deep Winter","Warm Autumn"],
        "black":["True Winter","Deep Winter","Bright Winter","Cool Winter"]
    } 
    for s in eye_map.get(eye,[]):
        scores[s]+=1

#lip color has 1 point
    lip=answers.get("lip_color","neutral")
    lip_map={
        "cool_pink":  ["True Summer","Cool Summer","True Winter","Cool Winter","Bright Winter"],
        "neutral":    ["Soft Summer","Soft Autumn","Light Summer","Light Spring"],
        "warm_peach": ["True Spring","Light Spring","Warm Spring","Bright Spring"],
        "warm_brown": ["True Autumn","Deep Autumn","Warm Autumn","Warm Spring"]
    }
    for s in lip_map.get(lip,[]):
        scores[s]+=1

    #vein color has 1 point
    vein=answers.get("vein_color","mixed")
    if wrist_data:
        photo_vein=wrist_data.get("vein_color","Mixed")
        if photo_vein=="Blue/Purple" and vein!="green":
            vein="blue_purple"
        elif photo_vein=="Green" and vein!="blue_purple":
            vein="green" # uses and to check photo analysis and user answer
    if vein=="green":
        for s in WARM_SEASONS: #for loop to score all warm seasons if vein is green
            scores[s]+=1
    elif vein=="blue_purple":
        for s in COOL_SEASONS:
            scores[s]+=1


    if undertone =="cool" and depth=="deep" and contrast =="high":
        scores["Deep Winter"]+=4

    if undertone=="cool" and clarity=="bright" and contrast=="high":
        scores["Bright Winter"]+= 4

    if undertone =="cool" and depth=="light" and contrast =="low":
        scores["Cool Summer"]+=4

    #Finds the best season
    best=max(scores, key=lambda k: scores[k]) # formula to find key with max value
    result=dict(SEASONS[best])
    result["season_name"]=best
    result["score"]=scores[best]
    return result

