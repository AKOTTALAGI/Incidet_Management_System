@app.post("/applications/{id}/delete") 
def application_delete(...): 
    admin(request) 
    db('DELETE FROM applications WHERE id=%s',(id,),write=True) 