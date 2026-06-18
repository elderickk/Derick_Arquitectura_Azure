import azure.functions as func
from shared.presenters import WebHtmlPresenter

def main(req: func.HttpRequest) -> func.HttpResponse:
    presenter = WebHtmlPresenter()
    html = presenter.render()
    return func.HttpResponse(
        body=html,
        mimetype="text/html",
        status_code=200
    )
