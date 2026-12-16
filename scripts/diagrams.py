"""Editable UML and schedule figures. Generates SVGs and PNGs with librsvg."""
from html import escape
import subprocess
import sys
from model import ROOT, FR, TRANSITIONS, TASKS, early, late, pred, active, EXAMS, calendar_index

NAVY='#233B50'
TEAL='#176657'
GRAY='#496171'
LIGHT='#EDF5F4'
RED='#9F4842'
DIR=ROOT/'diagrams'

class Figure:
    def __init__(self, width, height):
        self.width, self.height = width, height
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            '<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 L2 4 Z" fill="context-stroke"/></marker></defs>',
            f'<rect width="{width}" height="{height}" fill="white"/>',
        ]

    def put(self, value):
        self.parts.append(value)

    def text(self,x,y,value,size=16,bold=False,align='middle',color=NAVY):
        self.put(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{align}" fill="{color}">{escape(str(value))}</text>')

    def box(self,x,y,w,h,fill='white',border=GRAY,r=8):
        self.put(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{border}" stroke-width="1.3"/>')

    def edge(self,points, arrow=True, color=GRAY,dashed=False):
        coords=' '.join(f'{x},{y}' for x,y in points)
        self.put(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="1.5"'
                 + (' stroke-dasharray="6 5"' if dashed else '')
                 + (' marker-end="url(#arrow)"' if arrow else '') + '/>')

    def node(self,x,y,w,h,label,fill=LIGHT):
        self.box(x-w/2,y-h/2,w,h,fill)
        lines=label.split('\n')
        for i,line in enumerate(lines):
            self.text(x,y+5+(i-(len(lines)-1)/2)*18,line,15,i==0)

    def circle(self,x,y,r=8,fill=NAVY):
        self.put(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{NAVY}" stroke-width="1.5"/>')

    def diamond(self,x,y,w=20,h=13,fill='white'):
        self.put(f'<polygon points="{x},{y-h} {x+w},{y} {x},{y+h} {x-w},{y}" fill="{fill}" stroke="{GRAY}" stroke-width="1.5"/>')

    def terminal(self,x,y):
        self.circle(x,y,12,'white')
        self.circle(x,y,7)

    def save(self,name):
        svg=DIR/(name+'.svg')
        svg.write_text('\n'.join([*self.parts,'</svg>']),encoding='utf-8')
        subprocess.run(['rsvg-convert','-z','2','-o',str(svg.with_suffix('.png')),str(svg)],check=True)

def actor(fig,x,y,name):
    fig.circle(x,y-24,8,'white')
    fig.edge([(x,y-16),(x,y+6),(x-12,y+22)],False)
    fig.edge([(x,y+6),(x+12,y+22)],False)
    fig.edge([(x-14,y-8),(x+14,y-8)],False)
    fig.text(x,y+43,name,16,True)

def use_cases():
    f=Figure(950,725)
    f.box(155,20,640,680,'white',GRAY,0)
    f.text(176,51,'ThriftKart system boundary',18,True,'start')
    actors={'Seller':(64,177),'Buyer':(64,506),'Moderator':(874,207),'Mentor':(874,475)}
    links=[['Seller','Buyer'],['Seller'],['Buyer'],['Moderator'],['Seller'],['Buyer'],
           ['Buyer','Seller'],['Buyer','Seller'],['Buyer','Seller'],['Moderator','Mentor'],['Buyer','Seller'],['Buyer']]
    coords=[(410,98),(355,172),(355,242),(599,235),(355,314),(355,390),(355,466),
            (355,542),(355,618),(599,415),(599,542),(599,618)]
    labels=['Verify campus account','Create and submit listing','Search available books','Moderate listings','Edit or withdraw listing',
            'Reserve a book','Send structured enquiry','Coordinate handover','Record completion','Export adoption counts',
            'Real-time chat (future)','In-app payment (future)']
    f.box(484,499,250,158,'#FAF4EC','#A89070',6)
    for who,(ax,ay) in actors.items():
        for i,(x,y) in enumerate(coords):
            if who in links[i]:
                f.edge([(ax+(16 if ax<100 else -16),ay),(x,y)],False,'#AA986F' if i>=10 else '#A4B4BD')
    for i,((x,y),lab) in enumerate(zip(coords,labels)):
        tint='#FAF4EC' if i>=10 else LIGHT
        f.put(f'<ellipse cx="{x}" cy="{y}" rx="109" ry="29" fill="{tint}" stroke="{GRAY}" stroke-width="1.4"/>')
        f.text(x,y-3,FR[i][9],14,True)
        f.text(x,y+15,lab,15)
    for who,xy in actors.items():
        actor(f,*xy,who)
    f.text(609,682,'Shaded future use cases are deferred.',13)
    f.save('U01_Use_Cases')

def classes():
    f=Figure(970,730)
    def cls(x,y,w,title,fields,ops):
        h=38+20*(len(fields)+len(ops))+18
        f.box(x,y,w,h,'white',GRAY,0)
        f.box(x,y,w,31,LIGHT,GRAY,0)
        f.text(x+w/2,y+22,title,16,True)
        for i,line in enumerate(fields,1):
            f.text(x+10,y+29+20*i,line,14,False,'start')
        sep=y+37+20*len(fields)
        f.edge([(x,sep),(x+w,sep)],False)
        for i,line in enumerate(ops,1):
            f.text(x+10,sep+20*i,line,14,False,'start')
    cls(22,35,220,'Account',['id: UUID','verified: Boolean','roles: Role[]'],['verify(assertion): Session'])
    cls(335,35,267,'Listing',['id, ownerId: UUID','pricePaise, condition: Integer','status: ListingState','book: BookDetails'],['submit() / edit() / withdraw()'])
    cls(714,35,232,'ModerationCase',['id, listingId: UUID','reviewerId: UUID','reason: ReasonCode'],['decide(action, reason)'])
    cls(335,282,267,'Reservation',['id, buyerId, listingId: UUID','plan: HandoverPlan','confirmers: AccountId[]'],['reserve() / plan() / cancel()','confirm(participantId)'])
    cls(22,282,220,'Enquiry',['id, listingId: UUID','buyerId, sellerId: UUID','topic, response: Enum'],['send() / respond()'])
    cls(714,282,232,'BookDetails',['title, author, edition: Text','isbn: Optional<Text>'],['validate()'])
    cls(335,540,267,'Sale',['id, reservationId: UUID','completedAt: Instant'],['record(reservationId)'])
    cls(714,540,232,'AuditEvent',['id, entityId: UUID','action, timestamp'],['append()'])
    def mult(a,b,l,r,off=15):
        f.edge([a,b],False)
        if a[1]==b[1]:
            f.text(a[0]+11,a[1]-off,l,14,False,'start')
            f.text(b[0]-11,b[1]-off,r,14,False,'end')
        else:
            f.text(a[0]+13,a[1]+18,l,14,False,'start')
            f.text(b[0]+13,b[1]-9,r,14,False,'start')
    mult((242,102),(335,102),'1','0..*')
    mult((602,86),(714,86),'1','0..*')
    mult((459,191),(459,282),'1','0..*')
    mult((459,438),(459,540),'1','0..1')
    f.edge([(242,312),(282,312),(282,232),(384,232),(384,191)],False)
    f.text(258,302,'0..*',13); f.text(397,218,'1',13)
    f.edge([(132,171),(132,282)],False)
    f.text(147,232,'1',13); f.text(153,265,'0..*',13)
    f.edge([(602,170),(663,170),(663,322),(714,322)],False)
    f.diamond(615,170,13,6,NAVY)
    f.text(641,157,'1',14); f.text(700,309,'1',14)
    f.edge([(834,171),(960,171),(960,580),(946,580)],False)
    f.text(925,210,'1',14); f.text(915,566,'0..*',14)
    f.text(485,714,'BookDetails belongs to one Listing. Historical cases and sales remain individually addressable.',15)
    f.save('U02_Class')

def seq(name, participants, items):
    width=960
    columns=[95,350,610,865]
    f=Figure(width,76+sum(x[0] for x in items)+36)
    for x,label in zip(columns,participants):
        f.node(x,34,176,42,label)
        f.edge([(x,55),(x,f.height-18)],False,'#99ADBA',True)
    y=76
    frames=[]
    for space,kind,payload in items:
        if kind=='start':
            inset=12+14*len(frames)
            frames.append((y,inset))
            f.text(inset+9,y+19,payload,14,True,'start')
        elif kind=='end':
            top,inset=frames.pop()
            f.box(inset,top,width-2*inset,y-top+3,'none','#8AA0AD',0)
        elif kind=='branch':
            _,inset=frames[-1]
            f.edge([(inset,y),(width-inset,y)],False,'#8AA0AD',True)
            f.text(inset+9,y+19,payload,14,True,'start')
        else:
            a,b,label=payload
            f.edge([(columns[a],y+21),(columns[b],y+21)],True,TEAL,kind=='return')
            f.text((columns[a]+columns[b])/2,y+14,label,15)
        y+=space
    assert not frames
    f.save(name)

def sequences():
    q=lambda a,b,s:(43,'call',(a,b,s))
    r=lambda a,b,s:(38,'return',(a,b,s))
    alt=lambda s:(28,'start',s)
    other=lambda s:(28,'branch',s)
    end=(16,'end','')
    seq('U03_List_a_Book',['Seller','Listing service','Store / audit','Moderator'],[
        q(0,1,'submit(fields, price, condition)'),alt('alt [owner is eligible and fields pass BR-01 to BR-05]'),
        q(1,2,'save PendingReview + queue entry atomically'),r(2,1,'listing ID and state'),r(1,0,'PendingReview'),
        q(3,1,'decide(listingId, action, reason)'),alt('alt [authorized approval of permitted item]'),
        q(1,2,'write Active and approval event'),other('else [authorized rejection with reason]'),
        q(1,2,'write Rejected and reason'),other('else [invalid review or status]'),
        r(1,3,'deny and preserve state'),end,other('else [invalid fields or unauthorized seller]'),
        r(1,0,'return errors and preserve prior state'),end])
    seq('U04_Complete_a_Sale',['Buyer','Exchange service','Store / audit','Seller'],[
        q(0,1,'reserve(listingId)'),alt('alt [verified non-owner and Active]'),q(1,2,'claim unique live reservation and set Reserved'),
        q(0,1,'propose campus plan'),q(3,1,'accept campus plan'),q(1,2,'persist accepted meeting time and place'),
        alt('alt [handover occurs and both participants confirm]'),
        q(0,3,'meet and exchange book and payment in person'),q(0,1,'confirm(reservationId)'),
        q(1,2,'store first participant confirmation'),q(3,1,'confirm(reservationId)'),
        q(1,2,'create one Sale and set Sold atomically'),r(1,3,'completed exchange ID'),
        other('else [outsider, premature or repeated confirmation]'),r(1,0,'reject / return existing outcome without mutation'),
        other('else [participant cancels before completion]'),q(1,2,'clear confirmations and set Active'),end,
        other('else [ineligible or unavailable]'),r(1,0,'deny without creating reservation'),end])

def activities():
    f=Figure(950,682)
    for x,w,title in [(15,300,'Seller'),(315,305,'Marketplace'),(620,315,'Moderator')]:
        f.box(x,16,w,635,'none','#ADC2C5',0); f.box(x,16,w,35,LIGHT,'#ADC2C5',0)
        f.text(x+w/2,39,title,16,True)
    f.circle(165,78); f.node(165,132,190,43,'Enter or revise listing')
    f.node(468,132,190,43,'Validate fields and owner')
    f.diamond(468,209); f.node(165,209,180,43,'Correct returned errors')
    f.node(468,286,190,43,'Save PendingReview')
    f.node(777,286,190,43,'Review against policy')
    f.diamond(777,365); f.node(468,412,190,43,'Publish Active + audit')
    f.node(777,466,195,47,'Reject with reason + audit')
    f.node(165,522,185,43,'View reason and choose')
    f.diamond(165,574); f.terminal(468,595); f.terminal(165,627)
    for pts in [[(165,86),(165,110)],[(260,132),(373,132)],[(468,154),(468,196)],
                [(448,209),(255,209)],[(165,187),(165,154)],[(468,222),(468,264)],[(563,286),(682,286)],
                [(777,308),(777,352)],[(757,365),(468,365),(468,390)],[(777,378),(777,442)],
                [(680,466),(293,466),(293,522),(257,522)],[(165,544),(165,561)],
                [(145,574),(37,574),(37,132),(70,132)],[(165,587),(165,615)],[(468,434),(468,583)]]:
        f.edge(pts)
    for x,y,t in [(350,199,'[invalid]'),(502,251,'[valid]'),(630,355,'[approve permitted]'),
                  (852,420,'[reject, reason]'),(83,565,'[revise]'),(217,608,'[stop]')]:
        f.text(x,y,t,14)
    f.save('U05_Listing_Activity')

    f=Figure(950,755)
    for x,w,title in [(15,305,'Buyer and seller'),(320,610,'Marketplace')]:
        f.box(x,16,w,717,'none','#ADC2C5',0);f.box(x,16,w,35,LIGHT,'#ADC2C5',0);f.text(x+w/2,39,title,16,True)
    f.circle(170,76); f.node(170,122,205,42,'Buyer requests book')
    f.diamond(535,122); f.node(767,122,210,42,'Deny conflicting request')
    f.node(535,191,205,42,'Set Reserved atomically')
    f.node(170,254,210,53,'Agree at a campus point\nand hand over')
    f.diamond(535,254)
    f.node(767,306,209,46,'Clear confirmations / Active')
    f.node(535,349,231,45,'Accept first confirmation')
    f.diamond(535,420)
    f.node(170,471,222,50,'Wait for other participant')
    f.node(535,553,220,45,'Record exchange / Sold')
    f.terminal(767,187);f.terminal(767,363);f.terminal(535,629)
    for pts in [[(170,84),(170,101)],[(272,122),(515,122)],[(555,122),(662,122)],[(767,143),(767,175)],
                [(535,135),(535,170)],[(432,191),(170,191),(170,227)],[(275,254),(515,254)],
                [(555,254),(767,254),(767,283)],[(767,329),(767,351)],[(535,267),(535,327)],
                [(535,372),(535,407)],[(515,420),(170,420),(170,446)],
                [(170,496),(170,520),(338,520),(338,392),(535,392)],
                [(555,420),(890,420),(890,306),(872,306)],
                [(535,433),(535,530)],[(535,576),(535,617)]]:
        f.edge(pts)
    for x,y,t in [(620,111,'[unavailable]'),(590,161,'[eligible]'),(674,244,'[cancel]'),
                  (596,300,'[time reached]'),(379,410,'[waiting / invalid repeat]'),(779,410,'[cancel]'),
                  (610,504,'[second distinct]')]:
        f.text(x,y,t,14)
    f.node(430,306,153,34,'Wait for valid input')
    f.edge([(525,262),(430,289)],True)
    f.edge([(353,306),(332,306),(332,228),(535,228),(535,241)],True)
    f.text(416,276,'[too early / invalid]',13)
    f.text(481,695,'Participants may cancel up to completion. A retry never creates a second exchange.',15)
    f.save('U06_Purchase_Activity')

def states():
    f=Figure(980,687)
    position={'Draft':(158,154),'PendingReview':(431,154),'Active':(725,154),
              'Rejected':(431,347),'Reserved':(725,347),'Withdrawn':(324,532),'Sold':(725,532)}
    for state,(x,y) in position.items():
        f.node(x,y,146,49,state)
    f.circle(158,61);f.terminal(540,602)
    paths=[
        ('Initial','create','Draft',[(158,69),(158,129)],(193,103)),
        ('Draft','edit','Draft',[(98,129),(98,91),(232,91),(232,129)],(206,80)),
        ('Draft','submit','PendingReview',[(231,154),(358,154)],(295,143)),
        ('PendingReview','approve','Active',[(504,154),(652,154)],(578,143)),
        ('PendingReview','reject','Rejected',[(431,179),(431,322)],(460,251)),
        ('Rejected','edit','Draft',[(358,347),(158,347),(158,179)],(257,337)),
        ('Active','edit','Draft',[(725,129),(725,51),(276,51),(276,116),(206,116),(206,129)],(498,41)),
        ('Active','reserve','Reserved',[(705,179),(705,322)],(671,245)),
        ('Reserved','cancel','Active',[(748,322),(748,179)],(781,245)),
        ('Reserved','confirm','Reserved',[(798,334),(898,334),(898,372),(798,372)],(861,321)),
        ('Reserved','complete','Sold',[(725,372),(725,507)],(765,448)),
        ('Draft','withdraw','Withdrawn',[(113,179),(113,532),(251,532)],(179,522)),
        ('PendingReview','withdraw','Withdrawn',[(391,179),(391,483),(324,483),(324,507)],(355,472)),
        ('Rejected','withdraw','Withdrawn',[(438,372),(438,532),(397,532)],(472,446)),
        ('Active','withdraw','Withdrawn',[(798,154),(952,154),(952,471),(525,471),(525,555),(397,555)],(875,461)),
        ('Sold','finalize','Final',[(725,557),(725,602),(552,602)],(655,621)),
        ('Withdrawn','finalize','Final',[(324,557),(324,602),(528,602)],(400,621)),
    ]
    assert [p[:3] for p in paths]==[t[:3] for t in TRANSITIONS]
    for source,action,target,points,label in paths:
        f.edge(points)
        f.text(*label,action,14,True)
    f.text(490,659,'The transition register supplies guards. Final events preserve Sold or Withdrawn in storage.',15)
    f.save('U07_Listing_State')

def schedule():
    f=Figure(995,420)
    xy={'T01':(52,203),'M1':(139,203),'T02':(235,122),'T03':(235,285),'M2':(329,203),
        'T04':(425,92),'T05':(474,203),'T06':(425,327),'T07':(517,327),'T08':(597,203),
        'M3':(679,203),'T09':(767,122),'T10':(767,285),'T11':(858,203),'M4':(946,203)}
    for key,parents in pred.items():
        x,y=xy[key]
        for p in parents:
            a,b=xy[p]
            f.edge([(a+34,b),(x-34,y)],True,TEAL if early[p][1]==early[key][0]==late[key][0] and early[p][0]==late[p][0] else '#8399A4')
    for key,name,_,d,_,_,_ in TASKS:
        x,y=xy[key]
        f.node(x,y,68,53,f'{key}\n{d} d', '#D8EFE6' if early[key][0]==late[key][0] else 'white')
    f.text(498,390,'Shaded nodes are dependency-critical. Milestones have zero duration.',17)
    f.save('P01_Dependency_Network')

    f=Figure(1020,695)
    left=337; col=58; top=68; rowh=34
    for week in range(1,12):
        x=left+(week-1)*col
        f.box(x,top,col,510,'#F3E8DF' if week in EXAMS else ('#F0F5F7' if week%2 else 'white'),'none',0)
        f.text(x+col/2,45,'W'+str(week),16,True)
    def xcoord(weekday):
        return left+weekday*col/5
    for idx,(key,name,_,d,_,s,_) in enumerate(TASKS):
        y=top+17+idx*rowh
        f.text(20,y+5,f'{key}  {name}',15,not d,'start')
        if d:
            for prod in range(s,s+d):
                day=calendar_index(prod)
                f.box(xcoord(day),y-7,col/5+0.5,14,TEAL,'none',0)
        else:
            day=calendar_index(s-1)+1
            f.diamond(xcoord(day),y,8,8,NAVY)
    f.text(620,615,'Bars show staffed weekday blocks. Diamonds show checkpoints at close of work.',16)
    f.text(620,646,'Shaded Weeks 9–10 are exam blackout. The baseline closes in Week 7, Day 1.',16)
    f.save('P02_Gantt')

if __name__=='__main__':
    for draw in (use_cases,classes,sequences,activities,states,schedule):
        draw()
