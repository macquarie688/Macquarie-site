"""wording in Chinese, Malay and Tamil for the scrollable spine"""
KEY=[f'C{i}' for i in range(1,8)]+[f'T{i}' for i in range(1,13)]+[f'L{i}' for i in range(1,6)]+['S1','SI','CO']
def P(t):
    o=[]
    for l in t.strip().split('\n'):
        a=[x.strip() for x in l.split('|')];assert len(a)==4,l;o.append([a[0],a[1:]])
    assert len(o)==27,len(o);return o
def none(a,**k):return {n:(a+v if n!='SI' else v) for n,v in k.items()}
ZH=dict(h='滑到您不舒服的地方',sub='上下滑动脊椎，或点一下骨头，从颈椎一直看到尾骨。',tabs=['颈部','中背','下背','骨盆'],aj='跳到某个部位',aw='脊椎节段，从 C1 到尾骨',up='上一节',dn='下一节',af='身体的正面和背面，常见的不适部位以红色显示',front='正面',back='背面',tail='尾骨',
code={'S1':'骶骨','SI':'骶髂\u200b关节','CO':'尾骨'},cta='检查我的脊椎，$68',note='仅供参考，不是诊断。我们会先为您检查。如果是内脏问题，请看医生。',oh='这些神经连接的器官',
on=['眼睛','心脏','肺','食道','膈肌','胃','肝脏','胆囊','胰脏','脾脏','小肠','大肠','肾脏','膀胱','生殖器官'],
os=none('这一节不连接器官。这些神经',C1='控制平衡头部的小肌肉。',C2='负责后脑勺头皮的感觉，也带动颈部。',C6='控制二头肌、手腕和拇指。',C7='控制三头肌和中指。',L3='控制大腿前侧和膝盖。',L4='帮助伸直膝盖，并负责小腿内侧的感觉。',L5='帮助翘起脚掌和大脚趾。',SI='这是关节，本身不连接器官。旁边的骶神经通往膀胱和肠道。',CO='负责尾骨周围皮肤的感觉。'),
warn=['突然剧烈头痛，或一侧身体无力、麻木？请拨打 995。','胸痛并伴有呼吸困难或冒冷汗？请拨打 995。']+['胯下麻木、腿部无力，或大小便难以控制？请立即前往急诊部。']*2,
hs="font-family: 'Cormorant Garamond', 'Noto Serif SC', 'Songti SC', SimSun, serif; font-size: clamp(30px, 3.2vw, 40px); line-height: 1.28; font-weight: 600; letter-spacing: 0",ff="'Cormorant Garamond','Noto Serif SC','Songti SC',SimSun,serif",v='--w:26px;--wd:44px;--u:88px;--ud:92px',
lv=P('''寰椎，托住头部|后脑勺底部头痛|点头时觉得僵硬|后脑勺发际线下方酸痛
枢椎，负责转头|头痛延伸到一侧眼睛|很难转头看后方|后脑勺头皮一碰就痛
上颈部|头痛从脖子僵硬开始|脖子侧面酸痛|耳朵和下颌附近酸痛或发麻
颈部中段|从脖子到肩膀紧绷|肩膀总是耸着，放不下来|长时间用手机或电脑后僵硬
下颈部，连到肩膀|肩膀和上臂疼痛|手臂向旁边抬起时无力|肩胛骨上方酸痛
下颈部，连到拇指|疼痛从手臂延伸到拇指|拇指和食指发麻|弯手肘时无力
颈部底端，连到中指|手臂后侧疼痛|中指发麻|用力推时无力，例如做俯卧撑
颈部和背部的交界|无名指和小指发麻|握力变弱，开瓶盖吃力|脖子底端酸痛
上背顶端|上背顶端酸痛|上臂内侧不适|圆肩，胸口很难打开
上背|肩胛骨之间有灼热的酸痛|胸口上方紧绷|深呼吸时像被卡住
上背，与胸口同高|久坐办公后上背僵硬|很难长时间坐直|酸痛绕到胸前
两片肩胛骨之间|肩胛骨旁的硬结反复出现|咳嗽或打喷嚏时刺痛|背包或抱孩子后酸痛
肩胛骨中段|内衣背带的位置酸痛|肋骨像被带子勒紧|一到下午，背部就觉得累
肩胛骨下端|肩胛骨底部酸痛|疼痛沿着肋骨绕到前面|转身或伸手时疼痛
中背|背部正中间僵硬|躺着翻身时肋骨痛|站着煮饭后酸痛
中背，腰部以上|腰部以上、脊椎旁酸痛|上腹像被带子围住|打高尔夫或羽毛球挥拍时僵硬
下方的肋骨|肚脐高度有束紧感|倒车回头看时僵硬|长途开车后酸痛
最低的肋骨|最低的肋骨附近酸痛|身体侧弯时腰侧疼痛|转腰时僵硬
中背和下背的交界|腰部稍上方酸痛|疼痛延伸到髋部上方|弯腰后站直时疼痛
下背顶端|整个腰部酸痛|疼痛延伸到腹股沟或髋部前方|早上起床时僵硬
下背上段|下背酸痛|大腿前侧疼痛|爬楼梯时腿很沉重
下背中段|疼痛从大腿前侧到膝盖|上下楼梯时膝盖无力|很难从矮椅子上站起来
与髋骨同高|弯腰或搬重物后疼痛|疼痛经过膝盖到小腿内侧|膝盖突然发软
下背底端|疼痛从臀部到腿的外侧|脚背或大脚趾发麻|翘起脚趾时无力
脊椎的底座|疼痛从臀部到小腿|小脚趾和脚外侧麻木或刺麻|踮脚尖时无力
脊椎和骨盆的连接处|腰带下方，单侧疼痛|在床上翻身时更痛|可能延伸到臀部、髋部或腹股沟
脊椎的最末端|坐硬椅子时疼痛|从坐姿站起来时刺痛|常在跌倒或分娩后出现'''))
MS=dict(h='Skrol ke tempat yang sakit',sub='Skrol tulang belakang atau ketik mana-mana tulang, dari leher hingga ke tulang ekor.',tabs=['Leher','Belakang','Pinggang','Pelvis'],aj='Pergi ke satu bahagian',aw='Aras tulang belakang, dari C1 hingga tulang ekor',up='Naik satu aras',dn='Turun satu aras',af='Bahagian depan dan belakang badan, dengan kawasan yang biasa sakit berwarna merah',front='Depan',back='Belakang',tail='Ekor',
code={'S1':'Sakrum','SI':'Sendi SI','CO':'Tulang ekor'},cta='Periksa tulang belakang saya, $68',note='Panduan sahaja, bukan diagnosis. Kami periksa anda dahulu. Untuk masalah organ, jumpa doktor anda.',oh='Organ yang bersambung dengan saraf ini',
on=['Mata','Jantung','Paru-paru','Esofagus','Diafragma','Perut','Hati','Hempedu','Pankreas','Limpa','Usus kecil','Usus besar','Buah pinggang','Pundi kencing','Organ pembiakan'],
os=none('Tiada organ pada aras ini. Saraf ini ',C1='menggerakkan otot kecil yang mengimbangkan kepala anda.',C2='memberi rasa pada kulit kepala belakang dan menggerakkan leher.',C6='menggerakkan otot biseps, pergelangan tangan dan ibu jari.',C7='menggerakkan otot triseps dan jari tengah.',L3='menggerakkan bahagian depan paha dan lutut.',L4='meluruskan lutut dan memberi rasa pada sisi dalam betis.',L5='mengangkat kaki dan ibu jari kaki.',SI='Ini sendi, jadi tiada organnya sendiri. Saraf sakrum di sebelahnya menuju ke pundi kencing dan usus.',CO='memberi rasa pada kulit di sekeliling tulang ekor.'),
warn=['Sakit kepala teruk secara tiba-tiba, atau lemah atau kebas sebelah badan? Hubungi 995.','Sakit dada dengan sesak nafas atau berpeluh? Hubungi 995.']+['Kebas di celah paha, kaki lemah, atau sukar mengawal kencing atau buang air besar? Pergi ke A&E.']*2,
hs="font-family: 'Cormorant Garamond', Georgia, serif; font-size: clamp(34px, 3.6vw, 45px); line-height: 1.06; font-weight: 600; letter-spacing: -0.01em",ff="'Cormorant Garamond',Georgia,serif",v='--w:28px;--wd:46px;--u:110px;--ud:112px',
lv=P('''Atlas, menyokong kepala anda|Sakit kepala di pangkal tengkorak|Kaku apabila mengangguk|Sakit di bawah garis rambut belakang
Aksis, memusingkan kepala anda|Sakit kepala merebak ke sebelah mata|Sukar menoleh ke belakang|Kulit kepala belakang sakit disentuh
Leher atas|Sakit kepala bermula dengan leher kaku|Lenguh di sisi leher|Sakit atau kebas dekat telinga dan rahang
Tengah leher|Tegang dari leher ke bahu|Bahu sentiasa terangkat|Kaku selepas lama guna telefon
Leher bawah, ke bahu|Sakit di bahu dan lengan atas|Lemah apabila angkat lengan ke sisi|Lenguh di atas tulang belikat
Leher bawah, ke ibu jari|Sakit menjalar dari lengan ke ibu jari|Kebas di ibu jari dan jari telunjuk|Lemah apabila membengkokkan siku
Pangkal leher, ke jari tengah|Sakit di belakang lengan|Kebas di jari tengah|Lemah menolak, seperti tekan tubi
Pertemuan leher dan belakang|Kebas di jari manis dan kelingking|Genggaman lemah, sukar buka balang|Lenguh di pangkal leher
Paling atas belakang|Lenguh di bahagian atas belakang|Tidak selesa di dalam lengan atas|Bahu membongkok, sukar dibuka
Belakang atas|Lenguh pedih di antara tulang belikat|Ketat di bahagian atas dada|Tersekat apabila menarik nafas dalam
Belakang atas, separas dada|Kaku selepas berjam-jam di meja|Sukar duduk tegak lama|Lenguh yang merebak ke dada
Di antara tulang belikat|Simpulan di tulang belikat yang berulang|Sakit tajam apabila batuk atau bersin|Sakit selepas pikul beg atau dukung anak
Tengah tulang belikat|Lenguh di garisan tali bra|Rasa ketat di sekeliling rusuk|Belakang letih menjelang petang
Hujung tulang belikat|Lenguh di hujung bawah tulang belikat|Sakit ikut rusuk hingga ke depan|Sakit apabila memusing atau mencapai
Tengah belakang|Kaku di tengah-tengah belakang|Rusuk sakit apabila berpusing di katil|Lenguh selepas berdiri memasak
Tengah belakang, di atas pinggang|Lenguh di sisi tulang belakang|Rasa ketat di bahagian atas perut|Kaku ketika ayunan golf atau badminton
Rusuk bawah|Rasa ketat separas pusat|Kaku menoleh untuk undur kereta|Lenguh selepas memandu jauh
Rusuk paling bawah|Lenguh di rusuk paling bawah|Sakit di sisi apabila membongkok|Kaku apabila memusing pinggang
Pertemuan belakang tengah dan pinggang|Lenguh sedikit di atas pinggang|Sakit merebak ke atas pinggul|Sakit apabila menegakkan badan
Paling atas pinggang|Lenguh merentasi pinggang|Sakit ke celah paha atau depan pinggul|Kaku sebaik bangun pagi
Bahagian atas pinggang|Lenguh di seluruh pinggang|Sakit di bahagian depan paha|Kaki rasa berat ketika naik tangga
Tengah pinggang|Sakit dari depan paha ke lutut|Lutut lemah ketika naik tangga|Sukar bangun dari kerusi rendah
Separas tulang pinggul|Sakit selepas membongkok atau mengangkat|Sakit dari lutut ke sisi dalam betis|Lutut terasa hendak rebah
Pangkal pinggang|Sakit dari punggung ke sisi luar kaki|Kebas di atas kaki atau ibu jari kaki|Lemah apabila mengangkat jari kaki
Tapak tulang belakang anda|Sakit dari punggung ke betis|Kebas di jari kelingking dan sisi kaki|Lemah apabila berjengket
Pertemuan tulang belakang dan pelvis|Sakit sebelah, di bawah tali pinggang|Lebih sakit apabila berpusing di katil|Boleh merebak ke punggung atau celah paha
Hujung tulang belakang anda|Sakit apabila duduk di kerusi keras|Sakit tajam apabila bangun dari duduk|Sering selepas jatuh atau bersalin'''))
Z='\u200b'
TA=dict(h='வலிக்கும் இடத்துக்கு நகர்த்துங்கள்',sub='முதுகுத்தண்டை மேலும் கீழும் நகர்த்துங்கள், அல்லது ஓர் எலும்பைத் தட்டுங்கள்.',tabs=['கழுத்து','நடு முதுகு','கீழ் முதுகு','இடுப்பு'],aj='ஒரு பகுதிக்குச் செல்லுங்கள்',aw='முதுகுத்தண்டு நிலைகள், C1 முதல் வால் எலும்பு வரை',up='ஒரு நிலை மேலே',dn='ஒரு நிலை கீழே',af='உடலின் முன்புறமும் பின்புறமும், வழக்கமாக வலிக்கும் இடங்கள் சிவப்பில்',front='முன்புறம்',back='பின்புறம்',tail='வால்',
code={'S1':'சேக்ரம்','SI':'SI மூட்டுகள்','CO':'வால் எலும்பு'},cta='முதுகுத்தண்டுப் பரிசோதனை, $68',note='இது ஒரு வழிகாட்டி மட்டுமே, நோய் கண்டறிதல் அல்ல. முதலில் உங்களைப் பரிசோதிப்போம். உறுப்புப் பிரச்சினைக்கு உங்கள் மருத்துவரைப் பாருங்கள்.',oh='இந்த நரம்புகள் இணையும் உறுப்புகள்',
on=['கண்கள்','இதயம்','நுரை'+Z+'யீரல்','உணவுக்'+Z+'குழாய்','உதர'+Z+'விதானம்','இரைப்பை','கல்லீரல்','பித்தப்பை','கணையம்','மண்ணீரல்','சிறுகுடல்','பெருங்'+Z+'குடல்','சிறு'+Z+'நீரகங்கள்','சிறுநீர்ப்'+Z+'பை','இனப்'+Z+'பெருக்க உறுப்புகள்'],
os=none('இந்த நிலையில் உறுப்பு இணைப்பு இல்லை. இந்த நரம்புகள் ',C1='தலையைச் சமநிலையில் வைக்கும் சிறு தசைகளை இயக்குகின்றன.',C2='பின் தலைக்கு உணர்வு தருகின்றன, கழுத்தை அசைக்கின்றன.',C6='மேல் கைத் தசை, மணிக்கட்டு, கட்டைவிரலை இயக்குகின்றன.',C7='கையின் பின்புறத் தசையையும் நடுவிரலையும் இயக்குகின்றன.',L3='தொடையின் முன்புறத்தையும் முழங்காலையும் இயக்குகின்றன.',L4='முழங்காலை நேராக்குகின்றன, உள் காலுக்கு உணர்வு தருகின்றன.',L5='பாதத்தையும் கால் பெருவிரலையும் தூக்குகின்றன.',SI='இது ஒரு மூட்டு, எனவே தனி உறுப்பு இல்லை. அருகிலுள்ள நரம்புகள் சிறுநீர்ப்பைக்கும் குடலுக்கும் செல்கின்றன.',CO='வால் எலும்பைச் சுற்றியுள்ள தோலுக்கு உணர்வு தருகின்றன.'),
warn=['திடீரெனக் கடும் தலைவலி, அல்லது ஒரு பக்கம் பலவீனம் அல்லது மரத்துப்போதலா? 995ஐ அழையுங்கள்.','மூச்சுத்திணறல் அல்லது வியர்வையுடன் நெஞ்சுவலியா? 995ஐ அழையுங்கள்.']+['தொடையிடுக்கில் மரத்துப்போதல், கால் பலவீனம், அல்லது சிறுநீர், மலத்தை அடக்கச் சிரமமா? உடனே A&Eக்குச் செல்லுங்கள்.']*2,
hs="font-family: 'Cormorant Garamond', 'Noto Serif Tamil', 'Tamil Sangam MN', Georgia, serif; font-size: clamp(24px, 2.7vw, 34px); line-height: 1.34; font-weight: 600; letter-spacing: 0",ff="'Cormorant Garamond','Noto Serif Tamil','Tamil Sangam MN',Georgia,serif",v='--w:18px;--wd:32px;--u:110px;--ud:112px;--o:147px;--fw:wrap;--n:33.3%;--i:42px;--o2:217px;--n2:50%',
lv=P('''அட்லஸ், உங்கள் தலையைத் தாங்குகிறது|மண்டையோட்டின் அடியில் தலைவலி|தலையை ஆட்டும்போது இறுக்கம்|பின் தலைமுடி வரிக்குக் கீழே வலி
ஆக்சிஸ், உங்கள் தலையைத் திருப்புகிறது|ஒரு கண்ணுக்குப் பரவும் தலைவலி|திரும்பிப் பார்க்கச் சிரமம்|பின் தலையைத் தொட்டால் வலி
மேல் கழுத்து|கழுத்து இறுக்கத்தில் தொடங்கும் தலைவலி|கழுத்தின் பக்கவாட்டில் வலி|காது, தாடை அருகே வலி அல்லது கூச்சம்
கழுத்தின் நடுப்பகுதி|கழுத்திலிருந்து தோள் வரை இறுக்கம்|எப்போதும் உயர்ந்தே இருக்கும் தோள்கள்|நீண்ட நேரம் கைபேசி பார்த்தபின் இறுக்கம்
கீழ் கழுத்து, தோள் வரை|தோளிலும் மேல் கையிலும் வலி|கையைப் பக்கவாட்டில் தூக்கப் பலவீனம்|தோள்பட்டை எலும்பின் மேல் வலி
கீழ் கழுத்து, கட்டைவிரல் வரை|கை வழியாகக் கட்டைவிரல் வரை வலி|கட்டைவிரல், சுட்டுவிரலில் கூச்சம்|முழங்கையை மடக்கப் பலவீனம்
கழுத்தின் அடிப்பகுதி, நடுவிரல் வரை|கையின் பின்புறத்தில் வலி|நடுவிரலில் கூச்சம்|எதையாவது தள்ளும்போது பலவீனம்
கழுத்தும் முதுகும் சேரும் இடம்|மோதிர விரல், சுண்டுவிரலில் கூச்சம்|பிடி தளர்வு, மூடி திறக்கச் சிரமம்|கழுத்தின் அடிப்பகுதியில் வலி
மேல் முதுகின் உச்சி|மேல் முதுகின் உச்சியில் வலி|மேல் கையின் உட்புறத்தில் அசௌகரியம்|முன்னோக்கி வளைந்த தோள்கள்
மேல் முதுகு|தோள்பட்டைகளுக்கு இடையே எரியும் வலி|மேல் மார்பில் இறுக்கம்|ஆழ்ந்து மூச்சு விடும்போது பிடிப்பு
மேல் முதுகு, மார்பு மட்டத்தில்|நீண்ட மேசை வேலைக்குப் பின் இறுக்கம்|நீண்ட நேரம் நிமிர்ந்து உட்காரச் சிரமம்|மார்பு வரை சுற்றி வரும் வலி
தோள்பட்டை எலும்புகளுக்கு இடையே|தோள்பட்டை அருகே அடிக்கடி வரும் முடிச்சு|இருமினால், தும்மினால் குத்தும் வலி|பை அல்லது குழந்தையைத் தூக்கியபின் வலி
தோள்பட்டை எலும்புகளின் நடுவே|பிரா பட்டை இருக்கும் இடத்தில் வலி|விலா எலும்புகளைச் சுற்றி இறுக்கம்|பிற்பகலுக்குள் முதுகு சோர்வு
தோள்பட்டை எலும்பின் முனை|தோள்பட்டை எலும்பின் கீழ் முனையில் வலி|விலா வழியாக முன்புறம் வரும் வலி|திரும்பும்போது அல்லது எட்டும்போது வலி
நடு முதுகு|முதுகின் நடுவே இறுக்கம்|படுக்கையில் புரளும்போது விலா வலி|நின்று சமைத்தபின் வலி
நடு முதுகு, இடுப்புக்கு மேல்|இடுப்புக்கு மேல் முதுகுத்தண்டின் அருகே வலி|மேல் வயிற்றைச் சுற்றி இறுக்கம்|கோல்ஃப் அல்லது பூப்பந்து வீச்சில் இறுக்கம்
கீழ் விலா எலும்புகள்|தொப்புள் மட்டத்தில் இறுக்கம்|காரைப் பின்னால் எடுக்கத் திரும்ப இறுக்கம்|நீண்ட தூரம் கார் ஓட்டியபின் வலி
கடைசி விலா எலும்புகள்|கடைசி விலா எலும்புகள் அருகே வலி|பக்கவாட்டில் வளையும்போது வலி|இடுப்பைத் திருப்பும்போது இறுக்கம்
நடு முதுகும் கீழ் முதுகும் சேரும் இடம்|இடுப்புக்குச் சற்று மேலே வலி|இடுப்பின் மேல் பகுதிக்குப் பரவும் வலி|குனிந்து நிமிரும்போது வலி
கீழ் முதுகின் உச்சி|இடுப்பு முழுவதும் வலி|தொடையிடுக்கு வரை பரவும் வலி|காலையில் எழுந்ததும் இறுக்கம்
கீழ் முதுகின் மேல் பகுதி|கீழ் முதுகு முழுவதும் வலி|தொடையின் முன்புறத்தில் வலி|படி ஏறும்போது கால் கனக்கும்
கீழ் முதுகின் நடுப்பகுதி|தொடை முன்புறமிருந்து முழங்கால் வரை வலி|படிகளில் முழங்கால் பலவீனம்|தாழ்வான நாற்காலியிலிருந்து எழச் சிரமம்
இடுப்பெலும்பு மட்டத்தில்|குனிந்தபின், எடை தூக்கியபின் வலி|முழங்காலிலிருந்து உள் கால் வரை வலி|முழங்கால் மடங்கிவிடுவது போன்ற உணர்வு
கீழ் முதுகின் அடிப்பகுதி|பிட்டத்திலிருந்து காலின் வெளிப்புறம் வரை வலி|பாதத்தின் மேலே, பெருவிரலில் கூச்சம்|கால் விரல்களைத் தூக்கப் பலவீனம்
உங்கள் முதுகுத்தண்டின் அடித்தளம்|பிட்டத்திலிருந்து கெண்டைக்கால் வரை வலி|கால் சுண்டுவிரலில் மரத்துப்போதல்|நுனிக்காலில் நிற்கும்போது பலவீனம்
முதுகுத்தண்டும் இடுப்பெலும்பும் சேரும் இடம்|பெல்ட்டுக்குக் கீழே ஒரு பக்கம் வலி|படுக்கையில் புரளும்போது வலி அதிகம்|பிட்டம், இடுப்பு, தொடையிடுக்கு வரை பரவலாம்
முதுகுத்தண்டின் கடைசி முனை|கடினமான இருக்கையில் அமர்ந்தால் வலி|அமர்ந்து எழும்போது குத்தும் வலி|விழுந்தபின், பிரசவத்துக்குப் பின் வரலாம்'''))
for L in (ZH,MS,TA):
    assert len(L['on'])==15 and len(L['warn'])==4
