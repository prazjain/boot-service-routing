./reset_chatbot.sh
echo "First run - 'rasa train' if models dir is empty. Press any key to continue"
read key
docker build -f chatbot.Dockerfile -t rasa-faq-bot-chatbot .
docker network create rasa-faq-bot
docker run --name rasa-faq-bot-chatbot --network=rasa-faq-bot -p 5006:5005 -d rasa-faq-bot-chatbot
docker network connect rasabot rasa-faq-bot-chatbot
docker logs --follow rasa-faq-bot-chatbot