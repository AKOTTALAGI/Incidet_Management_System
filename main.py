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