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