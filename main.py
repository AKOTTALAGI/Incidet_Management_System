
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
===============


#5. POST /admin/login 

#Function: admin_password_login()  |  Explanation: Checks admin password and begins passkey enrollment. 

@app.post("/admin/login") 
def admin_password_login(...): 
    return password_enrollment(request,'admin',identifier.strip(),password) 

#6. POST /engineer/login 

#Function: engineer_password_login()  |  Explanation: Checks engineer password and begins passkey enrollment. 

@app.post("/engineer/login") 
def engineer_password_login(...): 
    return password_enrollment(request,'engineer',identifier.strip(),password) 

#7. GET /register 

#Function: register_page()  |  Explanation: Shows engineer registration form. 

@app.get("/register") 
def register_page(...): 
    return render(request,'auth.html',mode='register') 

#8. GET /register/passkey 

#Function: register_passkey_page()  |  Explanation: Shows passkey enrollment after registration. 

@app.get("/register/passkey") 
def register_passkey_page(...): 
    uid=request.session.get('passkey_enrollment_uid') 
    # Validate active user; render auth.html in enroll mode
==============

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
==============================


# 13. POST /api/passkeys/login/verify
@app.post("/api/passkeys/login/verify") 
def passkey_login_verify(...): 
    verified=verify_authentication_response(credential=credential,expected_challenge=challenge,expected_rp_id=WEBAUTHN_RP_ID,expected_origin=WEBAUTHN_ORIGIN,credential_public_key=bytes(row['public_key']),credential_current_sign_count=row['sign_count'],require_user_verification=True) 

# 14. GET /logout 
@app.get("/logout") 
def logout(...): 
    request.session.clear() 
    return redirect('/login') 

# 15. GET /dashboard 
@app.get("/dashboard") 
def dashboard(...): 
    u=current(request) 
    where,args=scope(u) 
    # Query incidents for selected 7/30/90 days 
    return render(request,'dashboard.html',user=u,stats=stats,recent=recent,...)

# 16. GET /incidents 
@app.get("/incidents") 
def incidents(...): 
    u=current(request) 
    where,args=scope(u) 
    rows,count,page,pages=pagination(request,BASE+where+' ORDER BY i.created_at DESC',args,page) 
=============================


=====================
# ---------------Mohit----------------

# 25. POST /applications/{id}/delete 

@app.post("/applications/{id}/delete") 
def application_delete(...): 
    admin(request) 
    db('DELETE FROM applications WHERE id=%s',(id,),write=True) 

# 26. GET /reports 

@app.get("/reports") 
def reports(...): 
    u=current(request) 
    where,args=scope(u) 
    # GROUP BY status, priority, application; compute resolution hours

# 27. GET /reports/export
@app.get("/reports/export") 
def export(...): 
    rows=db(BASE+where+' ORDER BY i.created_at DESC',args) 
    writer=csv.writer(output) 
    return StreamingResponse(iter([output.getvalue()]),media_type='text/csv')

 
# 28. GET /chatbot 
@app.get("/chatbot") 
def chatbot(...): 
    return render(request,'chatbot.html',user=current(request),faq=list(CHAT_FAQ.items()),insights=INSIGHTS    
=================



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
=======
