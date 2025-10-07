# Extend the official Rasa SDK image
FROM rasa/rasa-sdk:2.5.0
# Use subdirectory as working directory
WORKDIR /app
# Change back to root user to install dependencies
USER root
# Copy actions folder to working directory
COPY ./domain.yml /app
COPY ./actions /app/actions
#COPY ./ /app

#USER 1001
# Start the action server
#CMD ["start", "--actions", "actions.actions", "--debug"]