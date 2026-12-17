#Home Page
@app.get("/")
def root(request: Request):
    return redirect(
        '/dashboard' if request.session.get('uid') else '/login'
    )
#Login Page API
@app.get("/login")
def login_page(request: Request):
    return render(request, 'auth.html', mode='role_select')

#Admin Login API
@app.get("/admin/login")
def admin_login_page(request: Request):
    return render(request, 'auth.html', mode='login', role='admin')

#Engineer Login API
@app.get("/engineer/login")
def engineer_login_page(request: Request):
    return render(request, 'auth.html', mode='login', role='engineer')