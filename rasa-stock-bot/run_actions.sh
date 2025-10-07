./reset_actions.sh
docker build -f actions.Dockerfile -t rasa-stock-bot-actions .
docker network create rasa-stock-bot
docker run --name rasa-stock-bot-actions --network=rasa-stock-bot -p 5055:5055 -d rasa-stock-bot-actions
docker logs --follow rasa-stock-bot-actions