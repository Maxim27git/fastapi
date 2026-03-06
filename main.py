from fastapi import FastAPI,HTTPException
from typing import Optional
app=FastAPI()
@app.get("/")
def home()->dict[str,str]:
    return {"data": "message"}
@app.get('/contacts')
def contacts()->int:
    return 34
posts=[{'id':1,'title':'news1','body':'text1'},
{'id':2,'title':'news2','body':'text2'},
{'id':3,'title':'news3','body':'text3'}]
@app.get('/items/{id}')
def items(id:int)->dict:
    for post in posts:
        if post['id']==id:
            return post
    raise HTTPException(status_code=404,detail="not found")
@app.get('/search')
async def search(post_id:Optional[int]=None)-> dict:
    if post_id:
        for post in posts:
            if post['id']==post_id:
                return post
        raise HTTPException(status_code=404, detail="not found")
    else:
        return {'data': "No post id provided"}