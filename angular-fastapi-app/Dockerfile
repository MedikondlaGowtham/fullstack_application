# Use official Node image
FROM node:20

# Set the working directory
WORKDIR /app

# Copy only package.json and package-lock.json for layer caching
COPY package*.json ./

# Force clean install and skip optional native binaries
RUN npm install --no-optional --legacy-peer-deps

# Copy the rest of the application code
COPY . .

# Angular expects port 4200
EXPOSE 4200

# Start Angular dev server
CMD ["npm", "start"]
