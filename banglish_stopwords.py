banglish_stopwords = [
# Pronouns
"ami","aami","amra","tumi","tumio","tui","se","she","tara","tomra","apni","apnar",
"amar","tomar","tar","ei","shei","o","eyo","amader","tomader","tader","amiye","tumiye",

# Common verbs / auxiliaries (with variations)
"korechi","korchi","korbo","korlam","korse","korle","korte","korsi","korsiye","korsiye",
"hoile","hoisey","hoise","hoilo","hobe","hoy","hoyechhe","chilam","chilo","achhi","achi",
"chilona","chilena","hoina","hoyna","pabe","pachhi","pachhe","korche","korchhi","korlo",
"hoiye","hoye","hoyechhe","dekhe","dekhlam","dekhechhi","dekhechi","paben","pabeche",
"chole","cholechhe","cholechhi","cholechi","esechhe","esechhi","esechi","ese","ashe",
"aschi","aslam","aslo","ashechhe","ashechi","ashechhi","ghure","ghurechhe","ghurechi",
"ghurchhi","ghurelam","korey","korsechhe","korsechi","korsey","korlen","korlam","korli",

# Fillers / particles
"e","o","hu","ta","to","na","ni","k","r","rto","ba","ar","er","theke","tai","taiyo",
"taio","sey","eyo","tao","eikhane","oikhane","ekhane","okhane","ekhuni","ekhoni","ekhon",
"ekdom","bar","kothay","kothaye","kothayo","koto","kicchu","kichu","kichuta","shob","sob",

# Conjunctions
"ebong","kintu","karon","jodi","jodiyo","athoba","je","jehetu","ejonno","tabe","tarao",
"tai","taiyo","kintuo","tarao","athobao","ebo","baro","ar","oba","abo","taiyo","tai",

# Articles / common words / demonstratives
"ek","dui","tin","char","panch","choy","sat","aat","noy","dos","ai","oi","sei","shei",
"sheita","eita","ekta","eta","sei","shei","ta","ei shomoy","shei shomoy","amader","tomader",
"tader","ekhoni","ekhuni","ekhon","er","eikhane","oikhane","oikhane","ei","she","ey","eyo",

# Time / place / general words
"ekhono","agami","gese","gesechhe","kore","korchhi","korche","korlo","korlam","hoiye",
"hoise","hoye","hoyechhe","dekhe","dekhlam","dekhechhi","dekhechi","pabe","pachhi",
"pabe","paben","pabeche","chole","cholechhe","cholechhi","cholechi","esechhe","esechhi",
"esechi","ese","ashe","aschi","aslam","aslo","ashechhe","ashechi","ashechhi","ghure",
"ghurechhe","ghurechi","ghurchhi","ghurelam",

# Emphasis / slang / miscellaneous
"oo","ah","oh","hey","ha","haye","hmm","hmmm","eh","haay","arrey","arre","aye","toi",
"tai","eita","sheita","sei","seita","toh","too","to","too","tah","hah","yo","yay","nay",
"nayyy","oi","ey","oye","eii","eiii","aii","ooo","uuu","aa","eee","huh","hahh","hahhh",
"naaaa","naa","nooo","noy","noi","kemon","kemono","bhalo","bhaloey","khub","khubi","beshi",
"kom","kothin","shoja","besh","mojadar","mojadaray","thik","thikay","thikachhe","thikache",
"besh","khub","toh","tai","hoilo","hoiche","hoisey","korse","korsi","korchi","korbo","korlam"
]


with open("banglish_stopwords_500.txt", "w", encoding="utf-8") as f:
    for word in banglish_stopwords:
        f.write(word + "\n")
