./reset_actions.sh
docker build -f actions.Dockerfile -t rasa-faq-bot-actions .
docker network create rasa-faq-bot
docker run --name rasa-faq-bot-actions --network=rasa-faq-bot -p 5056:5055 -d rasa-faq-bot-actions
docker logs --follow rasa-faq-bot-actions