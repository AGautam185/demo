FROM node:20-alpine AS build

WORKDIR /app

COPY package.json ./
RUN npm install --legacy-peer-deps

COPY angular.json tsconfig*.json ./
COPY src ./src

RUN npm run build


FROM nginx:1.25-alpine

COPY --from=build /app/dist/demo-frontend /usr/share/nginx/html
COPY docker/runtime-env.sh /docker-entrypoint.d/40-runtime-env.sh

RUN chmod +x /docker-entrypoint.d/40-runtime-env.sh

EXPOSE 80

