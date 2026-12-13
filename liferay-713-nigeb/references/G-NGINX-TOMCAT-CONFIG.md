
**Preconditions:**
«نیاز به دسترسی سرور دارد». راه‌حل امن در سطح پورتال موجود نیست.
بر اساس فایل [ریزتسک_های اجرایی فاز ۴.docx]، این کار در لایه Linux/Nginx/DevOps تعریف شده و ماهیت آن Portal-UI نیست.[^1]
فایل زیر با این ایرادها اصلاح شده است: نبودن `HTTP → HTTPS redirect`، نبودن `TLS hardening`، ناقص بودن تنظیمات `gzip`، و نبودن `proxy timeout/buffer` برای پایداری Reverse Proxy.

**KB-Confirmed Admin UI Paths:**
بر اساس فایل [A-LIFERAY-ADMIN-MAP]، مسیر `Product Menu → Control Panel → Configuration → Server Administration` در پورتال وجود دارد.[^2]
بر اساس فایل [A-LIFERAY-ADMIN-MAP]، مسیر `Control Panel → Configuration → Gogo Shell` نیز وجود دارد، اما برای اعمال تنظیمات Nginx و SSL جایگزین ویرایش فایل‌های سرور نیست.[^2]

**Execution Steps:**

1. فایل فعلی Nginx را Backup بگیرید.
2. کانفیگ زیر را در Virtual Host دامنه `nigeb.ac.ir` قرار دهید.
3. سپس `nginx -t` را اجرا کنید و در صورت موفق بودن، `systemctl reload nginx` بزنید.
4. بعد از Deploy، با `curl -I http://nigeb.ac.ir` و `curl -I https://nigeb.ac.ir` صحت Redirect و Headerها را تست کنید.

**Paste Locations:**

- فایل مستند پروژه: `G-NGINX-TOMCAT-CONFIG.md`
- فایل سرور Nginx: ترجیحاً یک vhost مستقل مثل `/etc/nginx/sites-available/nigeb.ac.ir.conf`؛ در فایل اولیه، مسیر پیش‌فرض `/etc/nginx/sites-available/default` ذکر شده بود.[^1]

```markdown
# Liferay Nginx & Tomcat Configuration Guide
**مربوط به فاز:** فاز ۴ (بهینه‌سازی، امنیت و تحویل)
**پوشش تسک‌ها:** 4.1.1 (SSL/HTTPS)، 4.1.2 (Tomcat Reverse Proxy via Nginx)، 4.3.2 (Gzip Compression)
**هدف:** پنهان‌سازی پورت 8080، فعال‌سازی HTTPS، اعمال Redirect از HTTP به HTTPS، و بهینه‌سازی فشرده‌سازی جهت بهبود امنیت و Performance

## توضیح
در این فاز، Nginx در نقش Reverse Proxy جلوی Tomcat/Liferay قرار می‌گیرد تا:
- دسترسی مستقیم به پورت 8080 از بیرون حذف شود
- تمام ترافیک HTTP به HTTPS منتقل شود
- فشرده‌سازی Gzip برای محتوای متنی فعال شود
- پایداری ارتباط Proxy با Timeout و Buffer مناسب تقویت شود

## پیش‌نیازها
- دامنه `nigeb.ac.ir` به IP سرور متصل باشد
- فایل‌های SSL Certificate و Private Key روی سرور موجود باشند
- Tomcat/Liferay روی `127.0.0.1:8080` در حال اجرا باشد
- Nginx روی سرور نصب و فعال باشد

## فایل پیشنهادی Nginx
> مسیر پیشنهادی: `/etc/nginx/sites-available/nigeb.ac.ir.conf`

```nginx
server {
    listen 80;
    listen [::]:80;
    server_name nigeb.ac.ir;

    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name nigeb.ac.ir;

    # SSL certificate paths
    ssl_certificate /etc/ssl/certs/nigeb.crt;
    ssl_certificate_key /etc/ssl/private/nigeb.key;

    # TLS hardening
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers on;
    ssl_session_timeout 1d;
    ssl_session_cache shared:SSL:10m;
    ssl_session_tickets off;

    # Basic security headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    # Optional upload size tuning
    client_max_body_size 100m;

    # Gzip compression
    gzip on;
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 5;
    gzip_min_length 1024;
    gzip_types
        text/plain
        text/css
        text/xml
        application/javascript
        application/json
        application/xml
        application/xml+rss
        image/svg+xml;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_http_version 1.1;

        # Forwarded headers for upstream app
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto https;
        proxy_set_header X-Forwarded-Host $host;
        proxy_set_header X-Forwarded-Port 443;

        # Reverse proxy stability
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;

        # Buffer tuning
        proxy_buffering on;
        proxy_buffer_size 16k;
        proxy_buffers 16 16k;
        proxy_busy_buffers_size 64k;

        proxy_redirect off;
    }
}
```


## فعال‌سازی

در صورت استفاده از `sites-available/sites-enabled`:

```bash
sudo ln -s /etc/nginx/sites-available/nigeb.ac.ir.conf /etc/nginx/sites-enabled/nigeb.ac.ir.conf
sudo nginx -t
sudo systemctl reload nginx
```


## تست پس از اعمال

```bash
curl -I http://nigeb.ac.ir
curl -I https://nigeb.ac.ir
```


### انتظار می‌رود:

- درخواست HTTP با `301` به HTTPS Redirect شود
- پاسخ HTTPS بدون نمایش پورت 8080 در اختیار کاربر باشد
- محتوای متنی توسط Nginx با Gzip فشرده شود


## نکات مهم

- برای پنهان‌سازی واقعی پورت 8080، بهتر است Tomcat فقط روی `127.0.0.1` Listen کند
- اگر Firewall فعال است، فقط پورت‌های 80 و 443 باید Public باشند
- تنظیمات داخلی Application برای تشخیص صحیح HTTPS پشت Reverse Proxy باید جداگانه توسط تیم Server/App بررسی شود

<!--
Developed by: Mehdi Nikzad Semeskandi مهدی نیک‌زاد سمسکندی
Email: mehdi.nikzad2@gmail.com
-->
```

**Test & Rollback:**  
- قبل از اعمال، از فایل قبلی Backup بگیرید: `cp /etc/nginx/sites-available/default /etc/nginx/sites-available/default.bak` یا معادل vhost مستقل.  
- بعد از اعمال، اگر `nginx -t` خطا داد، Rollback فوری با بازگرداندن Backup انجام شود و سپس `systemctl reload nginx` اجرا شود.  
- برای تست نهایی، علاوه بر `curl -I`، یک تست مرورگر و یک تست Lighthouse نیز انجام شود؛ بر اساس فایل [ریزتسک_های اجرایی فاز ۴.docx]، Lighthouse در همین فاز به‌عنوان شاخص ارزیابی مطرح شده است.[^1]

**Risks:**  
- اگر Tomcat روی `0.0.0.0:8080` باز باشد، Nginx فقط ظاهر دسترسی را پنهان می‌کند و پورت هنوز ممکن است از بیرون Reachable بماند.  
- اگر Certificate path یا Permission اشتباه باشد، Nginx بالا نمی‌آید.  
- درباره تنظیم دقیق Propertyهای داخلی Liferay برای تشخیص Reverse Proxy و HTTPS: «این مورد در Knowledge Base تأیید نشده و از صحت آن در نسخه 7.1.3 CE مطمئن نیستم.»  
