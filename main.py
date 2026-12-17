from httpcore import Request


@app.get("/users")
def users_page(request: Request, page: int = 1):
    u = admin(request)
    rows, count, page, pages = pagination(
        request,
        "SELECT * FROM users ORDER BY id",
        (),
        page,
    )
    return render(request, "users.html", user=u, users=rows, count=count, page=page, pages=pages)

@app.post("/users/{id}/update") 
def users_update(request: Request, id: int):
    u = admin(request)
    

@app.get("/configuration") 
def configuration(request: Request): 
    u=admin(request) 
    return render(request,'configuration.html',user=u,sla=db('SELECT * FROM sla_configuration ORDER BY priority'),groups=db('SELECT * FROM groups ORDER BY name'))         