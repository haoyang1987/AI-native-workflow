import base64,json
img=base64.b64encode(open('scene_interview_v3.jpg','rb').read()).decode()
words=[
 dict(w="candidate",ph="/ˈkændɪdət/",pos="n.",cn="候选人；应试者",x=14,y=93,zx=17,zy=68,ex="The candidate waited outside the room.",opts=["候选人；应试者","面试官","证书"],why="场景主角，求职/竞选/考试三类阅读都高频"),
 dict(w="nervous",ph="/ˈnɜːvəs/",pos="adj.",cn="紧张的；不安的",x=15,y=39,zx=17,zy=46,ex="He felt nervous before the interview.",opts=["紧张的；不安的","自信的","疲倦的"],why="画面里汗珠和表情直接对应，情绪词在阅读态度题常见"),
 dict(w="qualification",ph="/ˌkwɒlɪfɪˈkeɪʃn/",pos="n.",cn="资格；资历；证书",x=40,y=70,zx=39,zy=58,ex="She has the right qualifications for the job.",opts=["资格；资历；证书","质量；品质","数量"],why="手里的证书对应，易和 quality / quantity 混，适合做干扰项"),
 dict(w="interview",ph="/ˈɪntəvjuː/",pos="n./v.",cn="面试；采访",x=62,y=36,zx=66,zy=55,ex="The interview lasted thirty minutes.",opts=["面试；采访","会议","讲座"],why="整页场景本身，写作和新闻类阅读都会用"),
 dict(w="impress",ph="/ɪmˈpres/",pos="v.",cn="给…留下深刻印象",x=84,y=72,zx=85,zy=58,ex="Her answers impressed the panel.",opts=["给…留下深刻印象","表达","压迫"],why="竖拇指的面试官对应；派生 impression / impressive 一起带出，易和 express / oppress 混"),
]
html=open('v3_tpl.html').read().replace('__IMG__','data:image/jpeg;base64,'+img).replace('__WORDS__',json.dumps(words,ensure_ascii=False))
open('english_comic_scene_interview_v3.html','w').write(html)
print(len(html))
