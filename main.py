FAQ=[('What is an incident?','An incident is an unplanned interruption or reduction in the quality of an IT service.'),('How do I create an incident?','Admins can open Incident Management, complete the Create Incident form and assign an engineer.'),('What is P1 priority?','P1 is Critical priority and requires immediate attention according to your support process.'),('How do I update a ticket?','Open an assigned ticket, choose its status, add resolution comments and save.'),('What is SLA?','A Service Level Agreement defines agreed service targets, such as response or resolution time.'),('How do I escalate?','Contact your support lead or admin and provide the ticket ID, impact and urgency.')]
@app.get('/chatbot')
def chatbot(request:Request):return render(request,'chatbot.html',user=current(request),faq=list(CHAT_FAQ.items()),insights=INSIGHTS)
@app.post('/api/chatbot')
async def chatbot_reply(request:Request):
    current(request);data=await request.json();text=str(data.get('message','')).strip().lower()[:500]
    if not text:return {'reply':'Please type a question.'}
    user=current(request)
    if user['role']=='admin':
        if 'top 5' in text or 'top five' in text:
            rows=db("SELECT concat(u.first_name,' ',u.last_name) name,COUNT(i.id) n FROM users u LEFT JOIN incidents i ON i.assigned_to=u.id AND i.status IN ('Resolved','Closed') WHERE u.role='engineer' GROUP BY u.id ORDER BY n DESC LIMIT 5")
            return {'reply':'Top 5 engineers: '+('; '.join(f"{r['name']}: {r['n']} resolved" for r in rows) or 'No engineers yet')}
        if 'most open' in text:
            r=db("SELECT concat(u.first_name,' ',u.last_name) name,COUNT(i.id) n FROM users u LEFT JOIN incidents i ON i.assigned_to=u.id AND i.status IN ('Open','In Progress') WHERE u.role='engineer' GROUP BY u.id ORDER BY n DESC LIMIT 1",one=True)
            return {'reply':f"{r['name']} has {r['n']} open/in-progress tickets." if r else 'No engineers yet.'}
        if 'sla compliance for each' in text:
            rows=db("SELECT concat(u.first_name,' ',u.last_name) name,COUNT(i.id) FILTER(WHERE i.resolved_at IS NOT NULL) total,COUNT(i.id) FILTER(WHERE i.resolved_at<=i.sla_due_at) met FROM users u LEFT JOIN incidents i ON i.assigned_to=u.id WHERE u.role='engineer' GROUP BY u.id ORDER BY name LIMIT 50")
            return {'reply':'; '.join(f"{r['name']}: {round(100*r['met']/r['total'])}%" if r['total'] else f"{r['name']}: N/A" for r in rows)}
        if 'lower performance' in text:
            rows=db("SELECT concat(u.first_name,' ',u.last_name) name,COUNT(i.id) FILTER(WHERE i.resolved_at IS NOT NULL) total,COUNT(i.id) FILTER(WHERE i.resolved_at<=i.sla_due_at) met FROM users u LEFT JOIN incidents i ON i.assigned_to=u.id WHERE u.role='engineer' GROUP BY u.id HAVING COUNT(i.id) FILTER(WHERE i.resolved_at IS NOT NULL)>0 AND 100.0*COUNT(i.id) FILTER(WHERE i.resolved_at<=i.sla_due_at)/COUNT(i.id) FILTER(WHERE i.resolved_at IS NOT NULL)<80 ORDER BY name")
            return {'reply':'Below 80% SLA: '+(', '.join(r['name'] for r in rows) or 'None')}
        if 'performance report' in text:return {'reply':'Open Reports & Analytics for organization metrics, or Engineers for individual performance. Use Export CSV for incident data.'}
        if 'training topics' in text:
            r=db("SELECT COUNT(*) FILTER(WHERE status IN ('Open','In Progress')) open,COUNT(*) FILTER(WHERE resolved_at IS NOT NULL AND resolved_at>sla_due_at) late FROM incidents",one=True)
            topics=[]
            if r['open']>10:topics.append('ticket prioritization and backlog management')
            if r['late']>0:topics.append('SLA monitoring and escalation')
            return {'reply':'Suggested training: '+(', '.join(topics) if topics else 'incident documentation and troubleshooting fundamentals')}
    for question,answer in CHAT_FAQ.items():
        q=question.lower()
        if text==q or text.rstrip(' ?')==q.rstrip(' ?'):return {'reply':answer}
    if 'p1' in text:return {'reply':CHAT_FAQ['What is P1 priority?']}
    if 'p2' in text:return {'reply':CHAT_FAQ['What is P2 priority?']}
    if 'p3' in text:return {'reply':CHAT_FAQ['What is P3 priority?']}
    if 'p4' in text:return {'reply':CHAT_FAQ['What is P4 priority?']}
    for q,a in CHAT_FAQ.items():
        words=[w for w in q.lower().replace('?','').split() if w not in ('what','is','an','a','how','do','i','the','my')]
        if words and all(w in text for w in words):return {'reply':a}
    return {'reply':'Try an FAQ question about incidents, priorities, SLA, reports, settings or support.'}

@app.get('/knowledge')
def knowledge(request:Request,q:str=''):
    u=current(request);rows=db('SELECT * FROM knowledge_base WHERE title ILIKE %s OR category ILIKE %s OR body ILIKE %s ORDER BY title',tuple(['%'+q+'%']*3))
    return render(request,'knowledge_base.html',user=u,articles=rows,q=q)
@app.post('/knowledge/save')
def knowledge_save(request:Request,title:str=Form(...),category:str=Form(...),body:str=Form(...),id:str=Form('')):
    admin(request)
    if id:db('UPDATE knowledge_base SET title=%s,category=%s,body=%s,updated_at=NOW() WHERE id=%s',(title,category,body,int(id)),write=True)
    else:db('INSERT INTO knowledge_base(title,category,body) VALUES(%s,%s,%s)',(title,category,body),write=True)
    return redirect('/knowledge')