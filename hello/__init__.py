import azure.functions as func
import json
import logging
from shared.services import GreetingService
from shared.publishers import RabbitMqPublisher, LoggerPublisher

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    # Injecting dependencies (SOLID Principle - DIP)
    greeting_service = GreetingService()
    publisher = RabbitMqPublisher()

    msj = req.params.get('msj')
    if not msj:
        try:
            req_body = req.get_json()
        except ValueError:
            pass
        else:
            msj = req_body.get('msj')

    if msj:
        try:
            greeting_msg = greeting_service.generate_greeting(msj)
            
            # Publish message to queue
            event_payload = json.dumps({
                "event": "greeting_generated",
                "recipient": msj,
                "message": greeting_msg
            })
            
            published = publisher.publish(event_payload)
            if not published:
                logging.warning("Could not publish to RabbitMQ. Falling back to logger publisher.")
                logger_pub = LoggerPublisher()
                logger_pub.publish(event_payload)

            return func.HttpResponse(
                body=json.dumps({
                    "message": greeting_msg,
                    "queue_published": published
                }),
                mimetype="application/json",
                status_code=200
            )
        except Exception as e:
            logging.error(f"Error processing request: {str(e)}")
            return func.HttpResponse(
                body=json.dumps({"error": str(e)}),
                mimetype="application/json",
                status_code=400
            )
    else:
        return func.HttpResponse(
            body=json.dumps({"error": "Por favor proporcione el parámetro msj"}),
            mimetype="application/json",
            status_code=400
        )
