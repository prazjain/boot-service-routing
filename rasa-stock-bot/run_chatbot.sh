./reset_chatbot.sh
echo "First run - 'rasa train' if models dir is empty. Press any key to continue"
read key
docker build -f chatbot.Dockerfile -t rasa-stock-bot-chatbot .
docker network create rasa-stock-bot
docker run --name rasa-stock-bot-chatbot --network=rasa-stock-bot -p 5005:5005 -d rasa-stock-bot-chatbot
docker network connect bot-network rasa-stock-bot-chatbot
docker logs --follow rasa-stock-bot-chatbot