@app.get('/notifications')
def notifications(request:Request):
    u=current(request);db("INSERT INTO notifications(user_id,incident_id,message) SELECT i.assigned_to,i.id,'SLA deadline approaching for INC'||LPAD(i.id::text,4,'0') FROM incidents i WHERE i.assigned_to=%s AND i.status IN ('Open','In Progress') AND i.sla_due_at BETWEEN NOW() AND NOW()+INTERVAL '1 hour' AND NOT EXISTS(SELECT 1 FROM notifications n WHERE n.user_id=i.assigned_to AND n.incident_id=i.id AND n.message LIKE 'SLA deadline approaching%%')",(u['id'],),write=True);rows=db('SELECT * FROM notifications WHERE user_id=%s ORDER BY created_at DESC LIMIT 100',(u['id'],))
    return render(request,'notifications.html',user=u,rows=rows)


@app.post('/notifications/read')
def mark_read(request:Request):
    u=current(request);db('UPDATE notifications SET is_read=TRUE WHERE user_id=%s',(u['id'],),write=True);return redirect('/notifications')

    
@app.get('/search')
def global_search(request:Request,q:str=''):
    u=current(request);term='%'+q[:100]+'%';where,args=scope(u)
    incidents=[]
    for r in db('SELECT i.id,i.title FROM incidents i'+where+' AND (i.title ILIKE %s OR CAST(i.id AS TEXT) ILIKE %s) ORDER BY i.id DESC LIMIT 20',args+[term,term]):incidents.append({'name':f"INC{r['id']:04d} · {r['title']}",'url':f"/incidents/{r['id']}"})
    applications=[]
    for r in db('SELECT id,name FROM applications WHERE name ILIKE %s ORDER BY name LIMIT 20',(term,)):
        if u['role']=='admin' or db('SELECT 1 FROM incidents WHERE application_id=%s AND assigned_to=%s LIMIT 1',(r['id'],u['id']),True):applications.append({'name':r['name'],'url':'/applications'})
    engineers=[{'name':r['name'],'url':f"/engineers/{r['id']}"} for r in db("SELECT id,concat(first_name,' ',last_name) name FROM users WHERE role='engineer' AND (first_name ILIKE %s OR last_name ILIKE %s) LIMIT 20",(term,term))] if u['role']=='admin' else []
    articles=[{'name':r['title'],'url':'/knowledge?q='+urlencode({'q':r['title']})[2:]} for r in db('SELECT title FROM knowledge_base WHERE title ILIKE %s LIMIT 20',(term,))]
    return render(request,'search.html',user=u,q=q,incidents=incidents,applications=applications,engineers=engineers,articles=articles)
