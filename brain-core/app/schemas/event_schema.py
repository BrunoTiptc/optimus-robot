class EventSchema(BaseModel):

    event: str
    source: str
    timestamp: datetime
    event_id: str
    payload: dict