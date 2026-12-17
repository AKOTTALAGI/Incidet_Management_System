@app.get('/incidents')
def incidents(request:Request,page:int=1,q:str='',status:str='',priority:str=''):
    u=current(request);where,args=scope(u)
    if q:where+=' AND (i.title ILIKE %s OR CAST(i.id AS TEXT) ILIKE %s)';args.extend(['%'+q+'%']*2)
    if status:where+=' AND i.status=%s';args.append(status)
    if priority:where+=' AND i.priority=%s';args.append(priority)
    rows,count,page,pages=pagination(request,BASE+where+' ORDER BY i.created_at DESC',args,page)
    apps=db('SELECT id,name FROM applications ORDER BY name')
    engineers=db("SELECT id,concat(first_name,' ',last_name) name FROM users WHERE role='engineer' ORDER BY first_name") if u['role']=='admin' else []
    return render(request,'incidents.html',user=u,rows=rows,count=count,page=page,pages=pages,link=lambda n:query_url(request,n),apps=apps,engineers=engineers,q=q,status=status,priority=priority)

@app.post('/incidents/create')
def create_incident(request:Request,title:str=Form(...),description:str=Form(''),application_id:int=Form(...),priority:str=Form(...),assigned_to:int=Form(...)):
    admin(request)
    if priority not in ('P1','P2','P3','P4'):raise HTTPException(400)
    if not db("SELECT id FROM users WHERE id=%s AND role='engineer'",(assigned_to,),True):raise HTTPException(400,'Invalid engineer')
    if not db('SELECT id FROM applications WHERE id=%s',(application_id,),True):raise HTTPException(400,'Invalid application')
    hours=db('SELECT hours FROM sla_configuration WHERE priority=%s',(priority,),True)['hours']
    db("INSERT INTO incidents(title,description,application_id,priority,assigned_to,sla_due_at) VALUES(%s,%s,%s,%s,%s,NOW()+(%s*INTERVAL '1 hour'))",(title,description,application_id,priority,assigned_to,hours),write=True)
    db('INSERT INTO notifications(user_id,incident_id,message) SELECT assigned_to,id,%s FROM incidents WHERE assigned_to=%s ORDER BY id DESC LIMIT 1',('New incident assigned: '+title,assigned_to),write=True)
    return redirect('/incidents')

@app.get('/incidents/{incident_id}')
def incident_detail(request:Request,incident_id:int):
    u=current(request);where,args=scope(u)
    row=db(BASE+where+' AND i.id=%s',args+[incident_id],True)
    if not row:raise HTTPException(404)
    engineers=db("SELECT id,concat(first_name,' ',last_name) name FROM users WHERE role='engineer' ORDER BY first_name") if u['role']=='admin' else []
    apps=db('SELECT id,name FROM applications ORDER BY name')
    return render(request,'detail.html',user=u,row=row,engineers=engineers,apps=apps)

@app.post('/incidents/{incident_id}/update')
def incident_update(request:Request,incident_id:int,status:str=Form(...),resolution_comments:str=Form(''),priority:str=Form(''),assigned_to:str=Form(''),title:str=Form(''),description:str=Form(''),application_id:str=Form('')):
    u=current(request);where,args=scope(u)
    row=db('SELECT i.id FROM incidents i'+where+' AND i.id=%s',args+[incident_id],True)
    if not row:raise HTTPException(404)
    if status not in ('Open','In Progress','Resolved','Closed'):raise HTTPException(400)
    if u['role']=='admin':
        if priority not in ('P1','P2','P3','P4'):raise HTTPException(400)
        if not db("SELECT id FROM users WHERE id=%s AND role='engineer'",(assigned_to,),True):raise HTTPException(400)
        db("UPDATE incidents SET title=%s,description=%s,application_id=%s,priority=%s,assigned_to=%s,status=%s,resolution_comments=%s,updated_at=NOW(),resolved_at=CASE WHEN %s IN ('Resolved','Closed') THEN COALESCE(resolved_at,NOW()) ELSE NULL END WHERE id=%s",(title,description,int(application_id),priority,int(assigned_to),status,resolution_comments,status,incident_id),write=True)
    else:
        db("UPDATE incidents SET status=%s,resolution_comments=%s,updated_at=NOW(),resolved_at=CASE WHEN %s IN ('Resolved','Closed') THEN COALESCE(resolved_at,NOW()) ELSE NULL END WHERE id=%s AND assigned_to=%s",(status,resolution_comments,status,incident_id,u['id']),write=True)
    db('INSERT INTO notifications(user_id,incident_id,message) SELECT assigned_to,id,%s FROM incidents WHERE id=%s AND assigned_to IS NOT NULL',('Incident status changed to '+status,incident_id),write=True)
    return redirect('/incidents/'+str(incident_id))

@app.post('/incidents/{incident_id}/delete')
def incident_delete(request:Request,incident_id:int):
    admin(request);db('DELETE FROM incidents WHERE id=%s',(incident_id,),write=True);return redirect('/incidents')