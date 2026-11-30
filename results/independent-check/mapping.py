# reader program name -> (our program id, track or None). Manual mapping by name, kind and degree.
MAJ = {
 ("Cultural Anthropology",None):("anthropology-ba",None), ("Art and Design",None):("art-and-design-ba",None),
 ("Art History",None):("art-history-ba",None), ("Biochemistry",None):("biochemistry-ba",None),
 ("Biology","BA"):("biology-ba",None), ("Biology","BS"):("biology-bs",None),
 ("Chemistry","BA"):("chemistry-ba",None), ("Chemistry","BS"):("chemistry-bs",None),
 ("Classics: Archaeology and History",None):("classical-studies-ba","Classics: Archaeology and History"),
 ("Classics: Language and Literature",None):("classical-studies-ba","Classics: Language and Literature"),
 ("Computer Science","BA"):("computer-science-ba",None), ("Computer Science","BS"):("computer-science-bs",None),
 ("Data Science",None):("data-science-ba",None), ("Economics",None):("economics-ba",None),
 ("Elementary Education Major",None):("education-elementary-ba","K-6 licensure without a second major or Teaching Diverse Learners"),
 ("Secondary Education Major",None):("education-secondary-ba","5-12 licensure"),
 ("Engineering Science (ENGS)","BA"):("engineering-science-ba",None), ("Engineering","BS"):("engineering-bs",None), ("Engineering Science","BA"):("engineering-science-ba",None), ("Elementary Education Major with certification",None):("education-elementary-ba","K-6 licensure"),
 ("Environmental Science",None):None, ("French",None):("french-ba",None), ("Gender Studies",None):("gender-studies-ba",None),
 ("Geology","BA"):("geology-ba",None), ("Geology","BS"):("geology-bs",None), ("German",None):("german-ba",None),
 ("German Studies",None):("german-studies-ba",None), ("Health and Movement Studies",None):("health-and-movement-studies-ba",None),
 ("History",None):("history-ba",None), ("International Studies",None):("international-studies-ba",None),
 ("Kinesiology and Integrative Physiology","BA"):("kinesiology-integrative-physiology-ba",None),
 ("Kinesiology and Integrative Physiology","BS"):("kinesiology-integrative-physiology-bs",None),
 ("Latin",None):("latin-ba",None), ("Mathematics",None):("mathematics-ba",None),
 ("Medieval-Renaissance Studies",None):("medieval-renaissance-studies-ba",None), ("Music",None):("music-ba",None),
 ("Nursing","BS"):("nursing-bs",None), ("Philosophy",None):("philosophy-ba",None), ("Physics",None):("physics-ba",None),
 ("Political Science",None):("political-science-ba",None), ("Psychology","BA"):("psychology-ba",None),
 ("Psychology","BS"):("psychology-bs",None), ("Sociology",None):("sociology-ba",None), ("Spanish",None):("spanish-ba",None),
 ("Sports Management",None):("sports-management-ba",None), ("Sustainability Studies",None):("sustainability-studies-ba",None),
 ("Theatre",None):("theatre-ba",None), ("Theological Studies",None):("theological-studies-ba",None),
 ("Education Studies",None):None, ("English",None):None, ("Business",None):("business-ba","Business (no track)"), ("Communication",None):("communication-ba","Communication (general)"),
}
TRK = {
 "Business: Analytics Track":("business-ba","Analytics"), "Business: Finance":("business-ba","Finance"),
 "International Business":("business-ba","International Business"), "Business: Management":("business-ba","Management"),
 "Business: Marketing":("business-ba","Marketing"), "Business: Technology & Design Management Track":("business-ba","Technology & Design Management"),
 "Communication":("communication-ba","Communication (general)"), "Communication: Media":("communication-ba","Media"),
 "Communication: Sports and Media":("communication-ba","Sports and Media"), "Communication: Public Relations":("communication-ba","Public Relations"),
 "Communication: Law and Leadership":("communication-ba","Law and Leadership"),
 "Social Justice":("education-studies-ba","Social Justice theme"), "Learning":("education-studies-ba","Learning theme"), "Policy":("education-studies-ba","Policy theme"),
 "Literary Studies Track":("english-ba","Literary Studies"), "Creative Writing Track":("english-ba","Creative Writing"),
 "Environmental Biology Track":("environmental-science-ba","Environmental Biology"), "Environmental Geology Track":("environmental-science-ba","Environmental Geology"),
 "Geochemistry Track":("environmental-science-ba","Geochemistry"), "Geophysics Track":("environmental-science-ba","Geophysics"),
 "Elementary Education Major with certification":("education-elementary-ba","K-6 licensure"),
 "The Secondary Education Major with certification":None, "All Grade Education Certification":("education-secondary-ba","P-12 licensure"),
}
MIN = {"Anthropology, Cultural":"anthropology-minor","Cultural Anthropology":"anthropology-minor","Classical Studies":"classics-minor","Archaeology":"archaeology-minor","Art":"art-minor","Design":"design-minor",
 "Art History":"art-history-minor","Asian Studies":"asian-studies-minor","Biochemistry":"biochemistry-minor","Biology":"biology-minor",
 "Business":"business-minor","Chemistry":"chemistry-minor","Classics: Archaeology and History":"classics-minor","Communication":"communication-minor",
 "Computer Science":"computer-science-minor","Creative Writing":"creative-writing-minor","Economics":"economics-minor","Education Studies":"education-minor",
 "English":"english-minor","Environmental Science":"environmental-science-minor","Environmental Studies":"environmental-studies-minor",
 "Film Studies":"film-studies-minor","French":"french-minor","Gender Studies":"gender-studies-minor","Geology":"geology-minor","German":"german-minor",
 "German Studies":"german-studies-minor","Greek":"greek-minor","Health and Movement Studies":"health-and-movement-studies-minor","History":"history-minor",
 "International Studies":"international-studies-minor","Journalism":"journalism-minor","Kinesiology and Integrative Physiology":"kinesiology-integrative-physiology-minor",
 "Latin":"latin-minor","Mathematics":"mathematics-minor","Statistics":"statistics-minor","Medieval-Renaissance Studies":"medieval-renaissance-studies-minor",
 "Music":"music-minor","Philosophy":"philosophy-minor","Physics":"physics-minor","Political Science":"political-science-minor","Psychology":"psychology-minor",
 "Race and Ethnic Studies":"race-and-ethnic-studies-minor","Sociology":"sociology-minor","Spanish":"spanish-minor","Theatre":"theatre-minor",
 "Theological Studies":"theological-studies-minor","World Religions":"world-religions-minor"}
def our_id(p):
    k=p['kind']
    if k=='major': return MAJ.get((p['program'],p.get('degree')), 'UNMAPPED')
    if k=='minor': return (MIN.get(p['program'],'UNMAPPED'),None)
    if k in('track','other'): return TRK.get(p['program'],'NOT MODELLED')
