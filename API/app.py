from fastapi import FastAPI
import random
import requests

app = FastAPI(title="pr - slogan")

relatives_db = [
    {"id": 111, "advice": "Если хочешь, делай, если не хочешь, не делай.."},
    {"id": 95, "advice": "Упал – вставай, встал - упай, чокопай, дабуи дабудай"},
    {"id": 123, "advice": "Не бойся делать то, что не умеешь и чему тебя не учили. "},
    {"id": 345, "advice": "Это фиаско, братан"},
    {"id": 254, "advice": "Сложно, очень сложно"},
    {"id": 255, "advice": "Страшно, очень страшно, мы не знаем что это такое "}, 
    {"id": 11, "advice": "Окак"},
    {"id": 458, "advice": "Терли свинки друг другу спинки"},
    {"id": 36, "advice": "Смерть в нищете, покой в роскоши"},
    {"id": 157, "advice": "Боги присылают орехи тем, у кого нет зубов"},
]

@app.get("/advice")
async def get():
    response = requests.get("https://api.adviceslip.com/advice!")
    
    random_slogan = random.choice(relatives_db)
    
    return {"slip": random_slogan}


if name == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8085)