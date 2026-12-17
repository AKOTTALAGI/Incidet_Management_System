
@app.get('/engineers')
def engineers(request:Request,page:int=1,q:str='',team:str=''):
    u=admin(request)
    sql="""SELECT u.id,concat(u.first_name,' ',u.last_name) name,g.name team,COUNT(i.id) FILTER(WHERE i.status IN ('Open','In Progress')) open,COUNT(i.id) FILTER(WHERE i.status IN ('Resolved','Closed')) resolved,COUNT(i.id) FILTER(WHERE i.resolved_at IS NOT NULL) sla_total,COUNT(i.id) FILTER(WHERE i.resolved_at IS NOT NULL AND (i.sla_due_at IS NULL OR i.resolved_at<=i.sla_due_at)) sla_met FROM users u LEFT JOIN groups g ON g.id=u.group_id LEFT JOIN incidents i ON i.assigned_to=u.id WHERE u.role='engineer'"""
    args=[]
    if q:sql+=' AND (u.first_name ILIKE %s OR u.last_name ILIKE %s OR u.employee_id ILIKE %s)';args.extend(['%'+q+'%']*3)
    if team:sql+=' AND g.name=%s';args.append(team)
    sql+=' GROUP BY u.id,g.name ORDER BY resolved DESC,u.id'
    rows,count,page,pages=pagination(request,sql,args,page)
    top=db("SELECT concat(u.first_name,' ',u.last_name) name,COUNT(i.id) n FROM users u LEFT JOIN incidents i ON i.assigned_to=u.id AND i.status IN ('Resolved','Closed') WHERE u.role='engineer' GROUP BY u.id ORDER BY n DESC,u.id LIMIT 5")
    teams=db('SELECT name FROM groups ORDER BY name')
    suggestions=[]
    for r in rows:
        if r['open']>5:suggestions.append((r['name'],'Higher number of open tickets','Focus on resolving older tickets','High'))
        elif r['sla_total'] and r['sla_met']*100/r['sla_total']<80:suggestions.append((r['name'],'Low SLA compliance','Improve response time and update ticket status','Medium'))
        elif r['resolved']==0:suggestions.append((r['name'],'No resolved tickets yet','Review assigned work and request mentoring','Low'))
    return render(request,'engineers.html',user=u,rows=rows,count=count,page=page,pages=pages,link=lambda n:query_url(request,n),top=top,teams=teams,suggestions=suggestions,q=q,team=team)
@app.get('/engineers/{id}')
def engineer_detail(request:Request,id:int):
    admin(request);r=db('SELECT id,first_name,last_name,email,employee_id FROM users WHERE id=%s AND role=\'engineer\'',(id,),True)
    if not r:raise HTTPException(404)
    tickets=db(BASE+' WHERE i.assigned_to=%s ORDER BY i.created_at DESC LIMIT 10',(id,))
    return render(request,'engineer_detail.html',user=current(request),engineer=r,tickets=tickets)
