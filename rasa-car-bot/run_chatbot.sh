./reset_chatbot.sh
echo "First run - 'rasa train' if models dir is empty. Press any key to continue"
read key
docker build -f chatbot.Dockerfile -t rasa-carprice-bot-chatbot .
docker network create rasa-carprice-bot
docker run --name rasa-carprice-bot-chatbot --network=rasa-carprice-bot -p 5007:5005 -d rasa-carprice-bot-chatbot
docker network connect bot-network rasa-carprice-bot-chatbot
docker logs --follow rasa-carprice-bot-chatbot
