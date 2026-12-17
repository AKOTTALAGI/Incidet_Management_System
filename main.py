<!-- 5. POST /admin/login  -->

<!-- Function: admin_password_login()  |  Explanation: Checks admin password and begins passkey enrollment.  -->

@app.post("/admin/login") 
def admin_password_login(...): 
    return password_enrollment(request,'admin',identifier.strip(),password) 


<!-- 6. POST /engineer/login  -->
<!-- Function: engineer_password_login()  |  Explanation: Checks engineer password and begins passkey enrollment.  -->

@app.post("/engineer/login") 
def engineer_password_login(...): 
    return password_enrollment(request,'engineer',identifier.strip(),password) 

<!-- 7. GET /register  -->
<!-- Function: register_page()  |  Explanation: Shows engineer registration form.  -->

@app.get("/register") 
def register_page(...): 
    return render(request,'auth.html',mode='register') 

<!-- 7. GET /register  -->
<!-- Function: register_page()  |  Explanation: Shows engineer registration form.  -->

@app.get("/register") 
def register_page(...): 
    return render(request,'auth.html',mode='register') 

<!-- 8. GET /register/passkey  -->
<!-- Function: register_passkey_page()  |  Explanation: Shows passkey enrollment after registration.  -->

@app.get("/register/passkey") 
def register_passkey_page(...): 
    uid=request.session.get('passkey_enrollment_uid') 
    # Validate active user; render auth.html in enroll mode