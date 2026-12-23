#!/data/data/com.termux/files/usr/bin/bash
cd ~/pocket-story-manager

if [ ! -f .env ]; then
    cp .env.example .env
    echo "Pehle .env file mein apni Telegram details bharo."
    nano .env
fi

python -m pip install -r requirements.txt
python -m app.main
