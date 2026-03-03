# from fastapi import FastAPI,HTTPException,Depends
# from fastapi.middleware.cors import CORSMiddleware
# from Database import get_connection,create_users_table
# from schemas import UserRegister,UserLogin
# from auth import verify_password,create_access_token,hash_password,get_current_user
# from fastapi.security import OAuth2PasswordRequestForm
# app=FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"],
#     allow_credentials=True
    
# )

# create_users_table()


# @app.post("/register")
# def register(user:UserRegister):
#     conn=get_connection()
#     hashed_password=hash_password(user.password)

#     try:
#         conn.execute(
#             "insert into users(username,password) values (?,?)",
#             (user.username,hashed_password)
#         )
#         conn.commit()
#     except:
#         raise HTTPException(status_code=400,detail="user already exists")
    
#     conn.close()
#     return {"message":"user registeration successful"}


# @app.post('/login')
# def login(form_data:OAuth2PasswordRequestForm=Depends()):
#     conn=get_connection()
#     cursor=conn.cursor()

#     cursor.execute("Select * from users where username =?", (form_data.username,))
#     user=cursor.fetchone()
#     conn.close()

#     if not user:
#         raise HTTPException(status_code=400,detail="invalid username")
    
#     if not verify_password(form_data.password,user["password"]):
#         raise HTTPException(status_code=400, detail="invalid password")
    
#     access_token=create_access_token(data={"sub":user["username"]})

#     return {
#         "access_token":access_token,
#         "token_type":"bearer"
#     }

# @app.get("/profile")
# def get_profile(current_user: str = Depends(get_current_user)):
#     return {"user": current_user}


from fastapi import HTTPException,Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Database import create_table,get_connection
from schemas import UserRegister,userLogin
from auth import hash_password,verify_password,create_access_token
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer

app=FastAPI()

app.add_middleware(CORSMiddleware,
                   allow_methods=["*"],
                   allow_headers=["*"],
                   allow_origins=["*"],
                   allow_credentials=True)


create_table()

@app.post("/register")
def register(user:UserRegister):
    conn=get_connection()
    hashed_password=hash_password(user.password)

    try:
        conn.execute(
            "insert into users(username,password) values(?,?)",
            (user.username,hashed_password)
        )
    except:
        raise HTTPException(status_code=400,detail="user already exists")
    
    conn.commit()
    conn.close()
    return {"message":"user registration successful"}


@app.post("/login")
def login(form_data:OAuth2PasswordRequestForm=Depends()):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("select * from users where username=?",(form_data.username,))
    user=cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=400,detail="invalid username")
    
    if not verify_password(form_data.password,user["password"]):
        raise HTTPException(status_code=400,detail="invalid password")
    
    access_token=create_access_token(data={"sub":user["username"]})

    return {
        "access_token": access_token,
        'token_type':"bearer"
    }



