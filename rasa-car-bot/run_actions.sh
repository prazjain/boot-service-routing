./reset_actions.sh
docker build -f actions.Dockerfile -t rasa-carprice-bot-actions .
docker network create rasa-carprice-bot
docker run --name rasa-carprice-bot-actions --network=rasa-carprice-bot -p 5057:5055 -d rasa-carprice-bot-actions
docker logs --follow rasa-carprice-bot-actions