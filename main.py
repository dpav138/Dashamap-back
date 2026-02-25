from pydantic import BaseModel
from typing import List
from fastapi import FastAPI


class PlaceSchema(BaseModel):
    id: int
    title: str

app = FastAPI()
@app.get("/places", response_model= List[PlaceSchema])
def get_places() -> list[dict]:
    return PLACES

PLACES =  [
      {
          "id": 1,
          "title": "Светланская улица",
          "coordinates": [131.8869, 43.1155],
          "address": "ул. Светланская, 71, Владивосток",
          "text": "Одна из главных улиц Владивостока, протянувшаяся вдоль берега бухты Золотой Рог. Здесь сосредоточены исторические здания начала XX века, магазины и кафе.",
          "visitDate": "2024-06-15",
          "photos": [
              "https://picsum.photos/seed/svetl1/800/500",
              "https://picsum.photos/seed/svetl2/800/500",
              "https://picsum.photos/seed/svetl3/800/500",
          ],
          "photosMaxVisible": 0,
      },
      {
          "id": 2,
          "title": "Набережная Цесаревича",
          "coordinates": [131.879, 43.112],
          "address": "Набережная Цесаревича, Владивосток",
          "text": "Живописная набережная с видом на залив Петра Великого. Прекрасное место для прогулок, особенно на закате.",
          "visitDate": "2024-07-03",
          "photos": [
              "https://picsum.photos/seed/nab1/800/500",
              "https://picsum.photos/seed/nab2/800/500",
          ],
      },
  ]



