# Create linux service to start Qwertycoind on System Start

On this page you will find description how to run Qwertycoind with JSON PRC as linux service. I use Ubuntu server 16.03 x64, but this description you can be applied to any of the linux versions with small changes.

1. Download latest linux version of Qwertycoin:

```
wget https://github.com/qwertycoin-org/qwertycoin/releases/download/v3.0.0/qwertycoin-cli-3.0.0-64bit.tar.gz
```

2. Unpack it to directory _/opt/qwertycoin/_:

```
sudo mkdir /opt/qwertycoin/
sudo tar -xf qwertycoin-cli-3.0.0-64bit.tar.gz -C /opt/qwertycoin/
```

3. To start service we will use user _qwertycoin_, so lets create it and manage permissions:

```
sudo useradd qwertycoin
sudo groupadd qwertycoin
sudo usermod -a -G qwertycoin qwertycoin
sudo chgrp -R qwertycoin /opt/qwertycoin/
sudo chmod -R 770 /opt/qwertycoin/
```

4. Create log file and add permision to write it:

```
sudo touch /var/log/qwertycoind
sudo chgrp -R qwertycoin /var/log/qwertycoind
sudo chmod -R 770 /var/log/qwertycoind
```

5. Lets check if everything is ok. Try to run daemon with _qwertycoin_ user permission:

```
sudo -u qwertycoin /opt/qwertycoin/Qwertycoind --data-dir=/opt/qwertycoin/.qwertycoin --log-file=/var/log/qwertycoind --restricted-rpc --enable-cors=*  --enable-blockchain-indexes --rpc-bind-ip=0.0.0.0 --rpc-bind-port=8197 --fee-address=QWC1L4aAh5i7cbB813RQpsKP6pHXT2ymrbQCwQnQ3DC4QiyuhBUZw8dhAaFp8wH1Do6J9Lmim6ePv1SYFYs97yNV2xvSbTGc7s
```

Stop it via entering `exit` inside daemon session.

6. You could pre-download blockchain bootstrap to speed-up process:

```
cd ./opt/qwertycoin/.qwertycoin
wget https://blockchain.qwertycoin.org/blockchain_$(date "+%Y-%m-%d")/snapshot_$(date "+%Y-%m-%d").tar.gz
tar -xvzf snapshot_$(date "+%Y-%m-%d").tar.gz
rm -f snapshot_$(date "+%Y-%m-%d").tar.gz
```

7. To start _Qwertycoind_ , we need to create service file in _/etc/systemd/system_:

```
nano /etc/systemd/system/qwertycoind.service
```

```
[Unit]
Description=Qwertycoind
Documentation=https://qwertycoin.org
After=syslog.target

[Service]
User=qwertycoin
ExecStart=/opt/qwertycoin/Qwertycoind --data-dir=/opt/qwertycoin/.qwertycoin --log-file=/var/log/qwertycoind --restricted-rpc --enable-cors=*  --enable-blockchain-indexes --rpc-bind-ip=0.0.0.0 --rpc-bind-port=8197 --fee-address=QWC1L4aAh5i7cbB813RQpsKP6pHXT2ymrbQCwQnQ3DC4QiyuhBUZw8dhAaFp8wH1Do6J9Lmim6ePv1SYFYs97yNV2xvSbTGc7s
SuccessExitStatus=143

[Install]
WantedBy=multi-user.target
```

Do not forget to change address to your wallet!

8. Run service:

```
sudo systemctl daemon-reload
sudo systemctl enable qwertycoind.service
sudo systemctl start qwertycoind.service
```

9. To check service status:

```
systemctl status qwertycoind.service
```

```
● qwertycoind.service - Qwertycoind
   Loaded: loaded (/etc/systemd/system/qwertycoind.service; enabled; vendor preset: enabled)
   Active: active (running) since Sat 2018-06-08 04:11:30 EDT; 37s ago
     Docs: https://qwertycoin.org
 Main PID: 1882 (Qwertycoind)
   CGroup: /system.slice/qwertycoind.service
           └─1882 /opt/qwertycoin/Qwertycoind --data-dir=/opt/qwertycoin/.qwertycoin 
lines 1-7/7 (END)
```