---
title: "Raspberry Pi Router Project: DHCP, NAT, Access Point, DNS Ad Blocking and VPN"
description: "Comprehensive Raspberry Pi project for router, DHCP, NAT, access point, DNS filtering, and VPN-focused home lab networking."
date: 2021-08-01
lastmod: 2026-12-25
topics: [raspberry-pi]
tags: ["projects", "linux", "raspberry-pi", "ssh", "dd", "vpn", "router", "block-ads", "openvpn", "encryption", "privacy", "security"]
aliases:
  - "/blog/2021/08/01/raspberry-pi-router-access-point-dns-block-ads-vpn/"
  - "/projects/linux/raspberry-pi/project-raspbery-pi-running-router-dhcp-nat-access-point-dns-block-advertising-vpn/"
---

Please note:<br>
<br>
    This post is still in "WORK IN PROGRESS" mode..<br>
<br>
    **USE AT YOUR OWN RESPONSIBILITY**<br>
<br>

> [!NOTE]
> Update, December 2026: these notes are for Raspberry Pi OS Buster (2021). Later versions changed several steps:
>
> - No default `pi` user or password (since April 2022).
> - `wpa_supplicant.conf` in the boot partition is ignored (since Bookworm, 2023). Use Raspberry Pi Imager to set the user, SSH and Wi-Fi.
> - NetworkManager replaces `dhcpcd`, so `/etc/dhcpcd.conf` is not used (since Bookworm).
> - `cmdline.txt` and `config.txt` are in `/boot/firmware/` (since Bookworm).

----

## Download latest Raspberry Pi OS version

- <https://www.raspberrypi.org/software/operating-systems/#raspberry-pi-os-32-bit>

----

## Copy Raspberry Pi OS into micro-sd card

- <https://www.raspberrypi.org/documentation/installation/installing-images/>

- <https://www.raspberrypi.org/documentation/installation/installing-images/mac.md>


```bash
diskutil list

(...)
/dev/disk4 (external, physical):  <<<<------- THAT IS MY EXTERNAL MICRO-SD CARD
   #:                       TYPE NAME                    SIZE       IDENTIFIER
   0:     FDisk_partition_scheme                        *31.9 GB    disk4
   1:             Windows_FAT_32 boot                    46.0 MB    disk4s1
   2:                      Linux                         31.9 GB    disk4s2
```

Unmount the disk

```bash
diskutil unmountDisk /dev/disk4
  Unmount of all volumes on disk4 was successful
```


After extracting the image file from the Raspberry Pi OS zip file,<br>
copy it using `dd` command into the SD-card disk.

Note the **/dev/rdisk4**, rdisk is the "raw disk", this speeds up the copying.

> You can check my other post about micro-sd writing speed test here [micro-SD card write speed test](/blog/micro-sd-card-write-speed-test/).

```bash
sudo dd bs=1m if=2021-05-07-raspios-buster-armhf-lite.img of=/dev/rdisk4; sync

1788+0 records in
1788+0 records out
1874853888 bytes transferred in 27.184011 secs (68968994 bytes/sec)
```

----

## Enable SSH and Wifi without monitor on Raspberry Pi

- <https://antonio.cloud/linux/raspberry-pi/raspberry-pi-install-and-connect-without-monitor/>

While I have the micro-sd card in the laptop, I want the Raspberry Pi to have SSH Server enabled and connect to a WiFi (wireless) network.

### enable ssh and add wpa_supplicant.conf config file

Remember to update for your settings, update for your wireless name, password and country.

For `priority`, the highest wins.

```bash
touch /Volumes/boot/ssh

touch /Volumes/boot/wpa_supplicant.conf

#vim /Volumes/boot/wpa_supplicant.conf

cat <<'EOF' > /Volumes/boot/wpa_supplicant.conf
ctrl_interface=DIR=/var/run/wpa_supplicant GROUP=netdev
update_config=1
country=GB

network={
        scan_ssid=1
        priority=5
        ssid="MY_WIFI_NAME"
        psk="MY_WIFI_PASSWORD"
        proto=RSN
        key_mgmt=WPA-PSK
        pairwise=CCMP
        auth_alg=OPEN
}

network={
        scan_ssid=1
        priority=0
        ssid="MY_OTHER_WIFI_NAME"
        psk="MY_OTHER_WIFI_PASSWORD"
        proto=RSN
        key_mgmt=WPA-PSK
        pairwise=CCMP
        auth_alg=OPEN
}

EOF
```

----

### additional extra Bonus step

#### disable IPv6

While in here, you can disable IPv6 for the Raspberry Pi.

add `ipv6.disable=1` almost at the end of the file `cmdline.txt`, just before the `init=/....` script that will run on first boot.

```bash
vim /Volumes/boot/cmdline.txt

console=serial0,115200 console=tty1 root=PARTUUID=xxxxaxxxa-xx rootfstype=ext4 elevator=deadline fsck.repair=yes rootwait quiet ipv6.disable=1 init=/usr/lib/raspi-config/init_resize.sh
```

#### disable Bluetooth

and to disable Bluetooth, add the below to the end of `config.txt` file

```bash
vim /Volumes/boot/config.txt

# Disable Bluetooth
dtoverlay=disable-bt
```

#### unmountDisk

Then `eject` the "*disk*", the micro-sd card

```bash
diskutil eject /dev/disk4
  Disk /dev/disk4 ejected
```

----

## Turn on your Raspberry PI connect via SSH and start the configurations

Insert the micro-sd card in the Raspberry Pi, turn the Raspberry Pi on and "look" for it on your router, or look for a new device on your wifi (wireless) network.

Then, SSH into the Raspberry Pi and let the fun stuff (configurations) begin!

In my case, I used `nmap` to find the new device on the network.

`nmap -sT -p 22 --open 192.168.1.0/24`

When you find your new device

`ssh pi@192.168.1.XXX` <<--- IP of the new device, Raspberry Pi

Raspberry Pi default password is `raspberry`

1) As soon as you connect to the Raspberry Pi, change the default password with `sudo passwd pi` command

```bash
sudo passwd pi

  New password:
  Retype new password:
  passwd: password updated successfully
```

2) Make sure your Raspberry Pi is up-to-date

```bash
sudo apt-get update
  (...)
  
  
sudo apt-get upgrade
  (...) 
```

or a shorter version with some extras

```bash
sudo su
#set +x

apt clean

apt update -y

apt full-upgrade -y

apt autoremove -y

apt install vim -y
```

Add your favourite aliases if you have some

```bash
 echo "alias ll='ls -alhF --group-directories-first --color=always'" >> /etc/bash.bashrc
```

Reboot and reconnect

3) Update the Raspberry Pi firmware (optional)

Updating the firmware this way is optional, and you normally do not need it: `apt` already installs the stable firmware.

> [!WARNING]
> `rpi-update` installs pre-release firmware and kernels, which can leave the system unstable or unable to boot. Raspberry Pi recommends it only for testing, or when one of its engineers asks you to use it. Back up first.

```bash
sudo rpi-update
```

4) Use Raspberry Pi's own config command

Review configurations and change what is meaningful for you.

I recommend giving the Raspberry Pi a meaningful name.

```bash
sudo raspi-config
```

Reboot

----

## Disable IPV6

(you can skip this step if you did this on the "additional bonus step" mentioned above.)

<https://www.raspberrypi.org/forums/viewtopic.php?t=256349>


Add `ipv6.disable=1` to the end of the line in the `/boot/cmdline.txt` file (it must stay as one single line)

Reboot

----

## Disable Bluetooth

If you don't need Bluetooth, you can disable it and remove unnecessary files

### config file

Edit the file `/boot/config.txt` and add the following to the end

```bash
sudo vim /boot/config.txt

dtoverlay=disable-bt
```

save and exit file

### disable on systemctl

```bash
sudo systemctl disable hciuart.service
sudo systemctl disable bluealsa.service
sudo systemctl disable bluetooth.service
```

### remove bluez files

```bash
sudo apt purge bluez
```

Reboot

----

## Install a second wifi device

Just physically connect the additional external USB device.

### additional drivers if required

> [!IMPORTANT]
> This is not the same for all the devices.
> You might need to research the correct drivers for your specific device.

I followed these instructions - <https://github.com/aircrack-ng/rtl8812au>

```bash
sudo apt-get install raspberrypi-kernel-headers

sudo apt install make gcc git

sudo apt install dkms
```

### clone repository for driver rtl8812au

```bash
git clone -b v5.6.4.2 https://github.com/aircrack-ng/rtl8812au.git
cd rtl*

(....)
```

remaining instructions here  - <https://github.com/aircrack-ng/rtl8812au>

---

## Setup one of the wireless devices as a Wireless Access Point

In this project I used the Raspberry Pi 4 onboard wireless as Access Point, device wlan0

* `wlan1` and `eth0` will connect to the internet, `eth0` gets priority

* `wlan0` will be the access point

The `192.168.3.0/24` network below is an example. Use any private range that does not overlap with your existing network, and keep it the same in every file.

for this, I used (and adapted to my setup) this guide <https://www.raspberrypi.org/documentation/configuration/wireless/access-point-routed.md>

```bash
sudo apt install hostapd

sudo systemctl unmask hostapd
sudo systemctl enable hostapd

sudo apt install dnsmasq

sudo apt install -y netfilter-persistent iptables-persistent

## sudo DEBIAN_FRONTEND=noninteractive apt install -y netfilter-persistent iptables-persistent
```

### Wireless static IP for wlan0

Define the wireless interface IP configuration

```bash
sudo vim /etc/dhcpcd.conf

interface wlan0
    static ip_address=192.168.3.1/24
    nohook wpa_supplicant
```

## Raspberry Pi with multiple wireless devices


### Use one wpa_supplicant.conf file per device wlan0 and wlan1

```bash
ll /etc/wpa_supplicant/

-rwxr-xr-x  1 root root  937 Apr 16 14:07 action_wpa.sh*
-rw-r--r--  1 root root  25K Apr 16 14:07 functions.sh
-rwxr-xr-x  1 root root 4.6K Apr 16 14:07 ifupdown.sh*
-rw-------  1 root root  506 Aug 20 16:38 wpa_supplicant.conf
-rw-------  1 root root  496 Aug 20 16:37 wpa_supplicant-wlan0.conf
-rw-------  1 root root  477 Aug 20 16:35 wpa_supplicant-wlan1.conf
```

### Enable wpa_supplicant service per device wlan0 and wlan1

```bash
systemctl enable wpa_supplicant@wlan0.service  
systemctl enable wpa_supplicant@wlan1.service  
systemctl disable wpa_supplicant.service  

systemctl start wpa_supplicant@wlan0.service  
systemctl start wpa_supplicant@wlan1.service  
systemctl stop wpa_supplicant.service  

systemctl status wpa_supplicant@wlan0.service  
systemctl status wpa_supplicant@wlan1.service  
systemctl status wpa_supplicant.service  


systemctl | grep wpa
wpa_supplicant@wlan0.service        loaded active running   WPA supplicant daemon (interface-specific version)
wpa_supplicant@wlan1.service        loaded active running   WPA supplicant daemon (interface-specific version)
system-wpa_supplicant.slice         loaded active active    system-wpa_supplicant.slice
```

### Persistent wifi wireless device

On the Raspberry Pi, the onboard wireless device wlan0 randomly became wlan1. Below was a solution to keep the Raspberry Pi wlan0 and wlan1 persistent across reboots.

> source and thank you to <https://www.raspberrypi.org/forums/viewtopic.php?f=36&t=198946>

```bash
cat /etc/udev/rules.d/72-wlan-geo-dependent.rules

## source
#      https://www.raspberrypi.org/forums/viewtopic.php?f=36&t=198946
#
##
#           +-----------------+
#           | 1-1.1.2 | 1-1.3 |
# +------+  +---------+-------+
# | eth0 |  | 1-1.1.3 | 1-1.2 |
# +------+  +-----------------+ (RPI USB ports with position dependent device names for up to 4 optional wifi dongles)
#
#
# | wlan0 | (onboard wifi)
#
ACTION=="add", SUBSYSTEM=="net", SUBSYSTEMS=="sdio", KERNELS=="mmc1:0001:1", NAME="wlan0"
ACTION=="add", SUBSYSTEM=="net", SUBSYSTEMS=="usb",  KERNELS=="1-1.1.2",     NAME="wlan1"
ACTION=="add", SUBSYSTEM=="net", SUBSYSTEMS=="usb",  KERNELS=="1-1.1.3",     NAME="wlan1"
ACTION=="add", SUBSYSTEM=="net", SUBSYSTEMS=="usb",  KERNELS=="1-1.3",       NAME="wlan1"
ACTION=="add", SUBSYSTEM=="net", SUBSYSTEMS=="usb",  KERNELS=="1-1.2",       NAME="wlan1"

# when using the lines below, only one WiFi device type can be used at a time
#ACTION=="add", SUBSYSTEM=="net", DRIVERS=="brcmfmac", NAME="wlan0"
#ACTION=="add", SUBSYSTEM=="net", DRIVERS=="rtl8192cu", NAME="wlan1"
```

----

## Enable routing and IP masquerading

```bash
sudo vim /etc/sysctl.d/routed-ap.conf

# https://www.raspberrypi.org/documentation/configuration/wireless/access-point-routed.md
# Enable IPv4 routing
net.ipv4.ip_forward=1
```

"Mask" your access point clients leaving your network.

Meaning, mask the `eth0` or `wlan1`, or whatever interface connects your Raspberry Pi to the internet side.

```bash
sudo iptables -t nat -A POSTROUTING -o wlan1 -j MASQUERADE
sudo iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE

sudo netfilter-persistent save


sudo cat /etc/iptables/rules.v4
```

Filtering rules are saved to the directory /etc/iptables/.  

If in the future you change the configuration of your firewall, make sure to save the configuration before rebooting.  

----

## Configure the DHCP and DNS services for the wireless network

```bash
sudo mv /etc/dnsmasq.conf /etc/dnsmasq.conf.orig

sudo vim /etc/dnsmasq.conf


interface=wlan0
# Listening interface

dhcp-range=192.168.3.101,192.168.3.199,255.255.255.0,12h
# Pool of IP addresses served via DHCP

domain=wlan03
# Local wireless DNS domain

address=/gw.wlan03/192.168.3.1
# Alias for this router
```

To ensure WiFi radio is not blocked on your Raspberry Pi, execute the following command:

```bash
sudo rfkill unblock wlan
```

----

## Configure the access point software

Create the hostapd configuration file, located at `/etc/hostapd/hostapd.conf`,  
to add the various parameters for your new wireless network.

```bash
sudo vim /etc/hostapd/hostapd.conf
```

Add the information below to the configuration file.  

```bash
country_code=GB

interface=wlan0
ssid=MYWIFI_AP_NAME

## for 2.4Ghz
#hw_mode=g
#channel=7

## for 5GHz
hw_mode=a
channel=36

macaddr_acl=0
auth_algs=1
ignore_broadcast_ssid=0

wpa=2
wpa_passphrase=MY_WIFI_AP_PASSWORD
wpa_key_mgmt=WPA-PSK

wpa_pairwise=TKIP
rsn_pairwise=CCMP
```

Note the line country_code=GB:  

it configures the computer to use the correct wireless frequencies in the United Kingdom.  

Adapt this line and specify the two-letter ISO code of your country.  See Wikipedia for a list of two-letter ISO 3166-1 country codes.

To use the 5 GHz band, you can change the operations mode from `hw_mode=g` to `hw_mode=a`.

Possible values for hw_mode are:

```bash
a = IEEE 802.11a (5 GHz) (Raspberry Pi 3B+ onwards)
b = IEEE 802.11b (2.4 GHz)
g = IEEE 802.11g (2.4 GHz)
```

Note that when changing the hw_mode, you may need to also change the channel - see Wikipedia for a list of allowed combinations.

### Set up hostapd.conf for a specific interface

To avoid conflicts between wlan0 and wlan1, I want the `hostapd` service to run only on the wlan0

```bash
cd /etc/hostapd/

sudo mv hostapd.conf wlan0.conf

systemctl | grep hostapd

sudo systemctl | grep wpa

sudo systemctl disable  wpa_supplicant@wlan0.service

sudo systemctl status  hostapd.service
sudo systemctl disable  hostapd.service

sudo systemctl stop hostapd.service

## here enable hostapd just on interface wlan0
sudo systemctl enable  hostapd@wlan0.service

ifconfig

sudo reboot
```

----

## Run your new wireless access point

Now restart your Raspberry Pi and verify that the wireless access point becomes automatically available.

```bash
sudo systemctl reboot
```

Once your Raspberry Pi has restarted, search for wireless networks with your wireless client.

The network SSID you specified in the file `/etc/hostapd/wlan0.conf` (renamed from `hostapd.conf` above) should now be present, and it should be accessible with the specified password.

----

## set up DHCP local WIFI for primary WLAN

<https://raspberrypi.stackexchange.com/questions/37920/how-do-i-set-up-networking-wifi-static-ip-address-on-raspbian-raspberry-pi-os/37921#use-different-wpa_supplicant-files>


wlan0 <--- Is the onboard wireless device used as the Wireless Access Point

wlan1 <--- Is the additional USB wireless device that connects to the local wireless for internet access

eth0 <-- if connected to local network, will also provide internet for the wireless users connected to the wireless access point on wlan0


```bash
ls -alhF /etc/wpa_supplicant/

  total 52K
  drwxr-xr-x  2 root root 4.0K Aug  2 09:19 ./
  drwxr-xr-x 82 root root 4.0K Aug  2 09:18 ../
  -rwxr-xr-x  1 root root  937 Apr 16 14:07 action_wpa.sh*
  -rw-r--r--  1 root root  25K Apr 16 14:07 functions.sh
  -rwxr-xr-x  1 root root 4.6K Apr 16 14:07 ifupdown.sh*
  -rw-r--r--  1 root root    0 Aug  2 09:19 wpa_supplicant.conf  <---- default wireless setup for all interfaces (I left this file empty)
  -rw-r--r--  1 root root  237 Aug  2 09:19 wpa_supplicant-wlan1.conf <------ this is the interface that I want the Raspberry Pi to use to connect to the wireless internet.
```

WORK-IN-PROGRESS

next to do


- Block Ads - will be a follow up from this post <https://antonio.cloud/linux/security/block-advertising-using-hosts-file/>

- OpenVPN - managed to make it work, just need to document it.

---

Happy learning

[Antonio Feijao UK](https://www.antoniofeijao.com/)
