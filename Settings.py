@app.get('/settings')
def settings(request:Request):return render(request,'settings.html',user=current(request),message=request.query_params.get('message',''))
@app.post('/settings/profile')
def profile_update(request:Request,first_name:str=Form(...),last_name:str=Form(...),email:str=Form(...)):
    u=current(request)
    if '@' not in email:raise HTTPException(400,'Invalid email')
    db('UPDATE users SET first_name=%s,last_name=%s,email=%s WHERE id=%s',(first_name,last_name,email.lower(),u['id']),write=True)
    return redirect('/settings?message=Profile+updated')
@app.post('/settings/password')
def password_update(request:Request,old:str=Form(...),new:str=Form(...),confirm:str=Form(...)):
    u=current(request);stored=db('SELECT password_hash FROM users WHERE id=%s',(u['id'],),True)['password_hash']
    if not checkpw(old,stored) or new!=confirm or len(new)<10:raise HTTPException(400,'Incorrect password or invalid new password')
    db('UPDATE users SET password_hash=%s WHERE id=%s',(hashpw(new),u['id']),write=True)
    request.session.clear();return redirect('/login')