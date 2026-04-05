FROM node:18
WORKDIR /app
# Copy package files first for better caching
COPY package*.json ./
RUN npm install
# Copy the rest of the code
COPY . .
EXPOSE 3000
CMD ["node", "app.js"]