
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
=======
#9. POST /register 

Function: register()  |  Explanation: Validates details, hashes password and inserts engineer. 

@app.post("/register") 
def register(...): 
    # Validate password, email and SUPPORT group 
    # INSERT INTO users (...) VALUES (...) RETURNING id 
    request.session['passkey_enrollment_uid']=user['id'] 

#10. POST /api/passkeys/register/options 

Function: passkey_registration_options()  |  Explanation: Generates WebAuthn registration challenge. 

@app.post("/api/passkeys/register/options") 
def passkey_registration_options(...): 
    options=generate_registration_options(rp_id=WEBAUTHN_RP_ID, rp_name='InciPalus', ...) 
    request.session['passkey_flow']='registration' 

#11. POST /api/passkeys/register/verify 

Function: passkey_registration_verify()  |  Explanation: Verifies credential and stores public key. 

@app.post("/api/passkeys/register/verify") 
def passkey_registration_verify(...): 
    verified=verify_registration_response(credential=credential,expected_challenge=challenge,expected_rp_id=WEBAUTHN_RP_ID,expected_origin=WEBAUTHN_ORIGIN,require_user_verification=True) 
    # INSERT INTO passkey_credentials (...) 

#12. POST /api/passkeys/login/options 

Function: passkey_login_options()  |  Explanation: Creates challenge for enrolled credential. 

@app.post("/api/passkeys/login/options") 
def passkey_login_options(...): 
    options=generate_authentication_options(rp_id=WEBAUTHN_RP_ID,allow_credentials=credentials,user_verification=UserVerificationRequirement.REQUIRED) 




@app.post("/applications/{id}/delete") 
def application_delete(...): 
    admin(request) 
    db('DELETE FROM applications WHERE id=%s',(id,),write=True) 

    @app.get("/reports") 
def reports(...): 
    u=current(request) 
    where,args=scope(u) 
    # GROUP BY status, priority, application; compute resolution hours

    @app.get("/reports/export") 
def export(...): 
    rows=db(BASE+where+' ORDER BY i.created_at DESC',args) 
    writer=csv.writer(output) 
    return StreamingResponse(iter([output.getvalue()]),media_type='text/csv')

@app.get("/chatbot") 
def chatbot(...): 
    return render(request,'chatbot.html',user=current(request),faq=list(CHAT_FAQ.items()),insights=INSIGHTS    

