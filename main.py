import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv

# ------------ Env Variables ------------
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_APP_TOKEN = os.getenv("SLACK_APP_TOKEN")



load_dotenv()
# ------------ END -------------


app=App(token=SLACK_BOT_TOKEN)




@app.message("hello")
def hello_there(say, ack):
    ack()
    say("Hello World")













if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()