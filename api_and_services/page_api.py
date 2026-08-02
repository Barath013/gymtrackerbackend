from fastapi import APIRouter,Header,Form
from database.db import db
from .page_service import ( addex,editex,exsplit )
from .auth_services import ( verify_token )
from bson import ObjectId

router = APIRouter()

@router.post("/split")
async def split(sp:exsplit,Auth = Header()):
    token = await verify_token(Auth.split(' ')[1])
    x = await db.user.update_one({"_id":ObjectId(token)},{"$set":{"split":{"sun":sp.sun,"mon":sp.mon,"tue":sp.tue,"wed":sp.wed,"thur":sp.thur,"fri":sp.fri,"sat":sp.sat}}})
    return "success"

@router.post("/add")
async def exname(ex:addex,Auth = Header()):
    t_id = Auth.split(' ')[1]
    print(Auth.split(' ')[0])
    id = await verify_token(t_id)
    await db.workout.insert_one({'user_id':id,"day":ex.day,
                                "ex-name":ex.name,"set":ex.set,
                                "rep":ex.rep,"weight":ex.weight})
    return "sucessfull"
@router.get("/day")
async def display(Auth = Header()):
    t_id = Auth.split(' ')[1]
    day = Auth.split(' ')[0]
    token = await verify_token(t_id)
    r = await db.workout.find({'user_id':token,"day":day},{'_id':0}).to_list(length=None)
    return r

@router.post("/edit")
async def edit(new : editex,Auth = Header()):
    token = await verify_token(Auth.split(' ')[1])
    x = db.workout.update_one({'user_id':token,'ex-name':new.oldname},{"$set":{'user_id':token,"day":new.day,
                                                                              "ex-name":new.newname,"set":new.set,
                                                                               "rep":new.rep,"weight":new.weight}})
    print("success")
@router.post("/split")
async def split(sp:exsplit,Auth = Header()):
    token = await verify_token(Auth.split(' ')[1])
    db.user.update_one({"_id":ObjectId(token)},{"$set":{"split":{"sun":sp.sun,"mon":sp.mon,"tue":sp.tue,"wed":sp.wed,"thur":sp.thur,"fri":sp.fri,"sat":sp.sat}}})
    return "success"
@router.get("/splits")
async def split(Auth = Header()):
    token = await verify_token(Auth.split(' ')[1])
    x = db.user.find_one({"_id":ObjectId(token)},{"_id":0,"split":1})
    return x['split']
