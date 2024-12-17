schema_brewery = {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "brewery_type": {"type": "string"},
        "address_1": {"type": "string", 'nullable': True},
        "address_2": {"type": "string", 'nullable': True},
        "address_3": {"type": "string",  'nullable': True},
        "city": {"type": "string"},
        "state_province": {"type": "string"},
        "postal_code": {"type": "string"},
        "country": {"type": "string"},
        "longitude": {"type": "string", 'nullable': True},
        "latitude": {"type": "string", 'nullable': True},
        "phone": {"type": "string", 'nullable': True},
        "website_url": {"type": "string", 'nullable': True},
        "state": {"type": "string"},
        "street": {"type": "string", 'nullable': True}
    }


schema_json_place_holder = {
        "id": {"type": "number"},
        "title": {"type": "string"},
        "body": {"type": "string"},
        "userId": {"type": "number"}
}