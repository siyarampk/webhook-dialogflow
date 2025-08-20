from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse
import uvicorn

app = FastAPI()

def main():
    print("Hello from webhook-dialogflow!")
    uvicorn.run(app,host="0.0.0.0",port=8080)

@app.get("/hello")
async def root():
    return {"message":"Hello World"}


@app.post("/")
async def handle_request(request:Request):
    payload = await  request.json()
    
    intent = payload['queryResult']['intent']['displayName']
    parameters = payload['queryResult']['parameters']

    print("intent", intent)
 
    if intent == "UpdatingBilling":
        
         return JSONResponse(content={
            "fulfillmentMessages": [
                {
                    "text": {
                        "text": [
                            """
                            {
                              "intent": "Billing Address change",
                              "confidence_score": 0.8
                            }
                            """
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            "Sure, I can help with address update"
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            "Please share your account number and  📞 mobile number for user verification."
                        ]
                    }
                }
            ]
        })

    if intent =="UpdatingBilling - custom":

        return JSONResponse(content={
            "fulfillmentMessages": [
                {
                    "text": {
                        "text": [
                            "Verifying User………"
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            ""  # optional space or placeholder
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            '''
                            {
                                "user_verified_success": true,
                                "account_number": 10001,
                                "phone_number": 9800098000,
                                "billing_address": "H45/03 , New Housten, New York"
                            }'''
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            "Thanks for sharing these details."  
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            "Based on your profile, your current billing address is 🏡 [H45/03 , New Housten, New York] "
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            "Let me know the new billing address to be updated ✅ ."
                        ]
                    }
                }
            ]
        })
    

    
    
    if intent == "new_address":
        
         return JSONResponse(content={
            "fulfillmentMessages": [
                {
                    "text": {
                        "text": [
                            "Sure, before I update, let me validate your new address for serviceability."
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            "Validating New Address for serviceability……… ✅"
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            '''{
                            "new_address": "D55, Denver Street, New Jersey",
                            "is_serviceable": true,
                            "billing_address_updated_success ": true
                            }'''
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            "Address Validation completed."
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            "The same has been updated as billing address in your profile."
                        ]
                    }
                },
                {
                    "text": {
                        "text": [
                            "I'm glad I could help! Is there anything else you need assistance with? 😊 "
                        ]
                    }
                }
            ]
        })

    

if __name__ == "__main__":
    main()