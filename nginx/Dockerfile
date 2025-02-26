FROM nginx:1.25

RUN rm /etc/nginx/conf.d/default.conf
COPY nginx.conf /etc/nginx/conf.d
COPY certificates/humanitarianengineering_xyz_chain.crt /etc/nginx/ssl/humanitarianengineering_xyz_chain.crt
COPY certificates/humanitarianengineering_xyz.key /etc/nginx/ssl/humanitarianengineering_xyz.key