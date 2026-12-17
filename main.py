@app.post('/configuration/sla')
def config_sla(request:Request,priority:str=Form(...),hours:int=Form(...)):
    admin(request)
    if priority not in ('P1','P2','P3','P4') or not 1<=hours<=720:raise HTTPException(400)
    db('UPDATE sla_configuration SET hours=%s WHERE priority=%s',(hours,priority),write=True)
    return redirect('/configuration')
@app.post('/configuration/group')
def config_group(request:Request,code:str=Form(...),name:str=Form(...)):
    admin(request);db('INSERT INTO groups(group_code,name) VALUES(%s,%s)',(code.strip(),name.strip()),write=True)
    db('INSERT INTO support_groups(group_code,name) VALUES(%s,%s) ON CONFLICT DO NOTHING',(code.strip(),name.strip()),write=True)
    return redirect('/configuration')
@app.get('/settings')
def settings(request:Request):return render(request,'settings.html',user=current(request),message=request.query_params.get('message',''))