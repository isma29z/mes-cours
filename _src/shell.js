/* ===================== Moteur de faux bash (Debian 13) ===================== */
var SH = (function(){
'use strict';
const NOW = new Date();
const MOIS=['janv.','févr.','mars','avril','mai','juin','juil.','août','sept.','oct.','nov.','déc.'];
class NeedAsk { constructor(prompt,secret,stream){this.prompt=prompt;this.secret=!!secret;this.stream=!!stream;} }
class ExitErr { constructor(code){this.code=code;} }

/* ---------- état ---------- */
let S; // état global (sauvegardable)
function node(t,m,u,g,x){return Object.assign({t,m,u,g,mt:Date.now()-Math.floor(Math.random()*9e8)},x||{});}
function D(m,u,g,ch){return node('d',m,u,g,{ch:ch||{}});}
function F(m,u,g,c){return node('f',m,u,g,{c:c||''});}
function L(target){return node('l',0o777,'root','root',{to:target});}
function C(m,u,g,maj,min){return node('c',m,u,g,{maj,min});}
function B(m,u,g,maj,min){return node('b',m,u,g,{maj,min});}
function X(name,u){return node('f',0o755,'root','root',{c:'\x7fELF (exécutable '+name+')',bin:name});}

const CIGALE="La Cigale, ayant chanté\nTout l'été,\nSe trouva fort dépourvue\nQuand la bise fut venue :\nun seul petit morceau\nDe mouche ou de vermisseau.\nElle alla crier famine\nChez la Fourmi sa voisine,\nLa priant de lui prêter\nQuelque grain pour subsister\nJusqu'à la saison nouvelle.\n\"Je vous paierai,\nAvant Oût, foi d'animal,\nIntérêt et principal.\"\nLa Fourmi n'est pas prête :\nC'est là son moindre défaut.\nQue faisiez-vous au temps chaud ?\nDit-elle à cette emprunteuse.\n- Nuit et jour à tout venant\nJe chantais, ne vous déplaise.\n- Vous chantiez ? j'en suis fort aise.\nEh bien! dansez maintenant.";
const ANNUAIRE="aidubois;laure;13013\nametto;lucie;13008\natant;charles;13013\nbareau;emile;13014\nbenard;pierre;27101\ncoline;severine;13008";
const SORTIES_CXX=`#include <iostream>
using namespace std;

int main (void)
{
    cout << "Cette ligne a été écrite sur la sortie standard" << endl ;
    cerr << "Cette ligne a été écrite sur la sortie d'erreur" << endl ;
    cout << "Cette ligne a été écrite sur la sortie standard" << endl ;
    cerr << "Cette ligne a été écrite sur la sortie d'erreur" << endl ;
    return 0;
} // main()
`;
const BASHRC=`# ~/.bashrc: executed by bash(1) for non-login shells.
# If not running interactively, don't do anything
case $- in
    *i*) ;;
      *) return;;
esac
HISTCONTROL=ignoreboth
shopt -s histappend
HISTSIZE=1000
HISTFILESIZE=2000
shopt -s checkwinsize
# enable color support of ls and also add handy aliases
if [ -x /usr/bin/dircolors ]; then
    test -r ~/.dircolors && eval "$(dircolors -b ~/.dircolors)" || eval "$(dircolors -b)"
    alias ls='ls --color=auto'
    alias grep='grep --color=auto'
fi
# some more ls aliases
#alias ll='ls -l'
#alias la='ls -A'
`;
const PROFILE=`# ~/.profile: executed by the command interpreter for login shells.
# the default umask is set in /etc/login.defs
#umask 022
if [ -n "$BASH_VERSION" ]; then
    if [ -f "$HOME/.bashrc" ]; then
        . "$HOME/.bashrc"
    fi
fi
if [ -d "$HOME/bin" ] ; then
    PATH="$HOME/bin:$PATH"
fi
`;
const LOGOUT="# ~/.bash_logout: executed by bash(1) when login shell exits.\n";

/* commandes externes : nom -> répertoire */
const EXT_BIN=('ls cat tac less more head tail wc cut tr sort uniq grep egrep nl rev tee seq sed awk paste diff cmp '+
 'cp mv rm mkdir rmdir touch ln chmod chown chgrp file stat find du df mount umount lsblk date cal uname hostname uptime '+
 'free ps kill sleep id groups who w tty mesg write wall whoami env printenv which whereis man whatis apropos info '+
 'nano mousepad thunar su sudo passwd chsh chfn basename dirname realpath true false echo pwd test yes '+
 'ip ping clear bash sh md5sum xargs top lsb_release apt-get dmesg').split(' ');
const EXT_SBIN=('adduser useradd deluser userdel addgroup groupadd delgroup groupdel usermod grpck pwck fdisk '+
 'update-ca-certificates shutdown reboot apt makewhatis').split(' ');
const BUILTINS=('cd pwd echo umask type help exit history alias unalias export unset set shopt read printf kill test '+
 'true false source enable logout jobs bg fg wait').split(' ');
const KEYWORDS='if then else elif fi for while do done case esac function in until select time'.split(' ');

function freshState(){
 const ME='user';
 const bin={};EXT_BIN.forEach(n=>bin[n]=X(n));
 // droits spéciaux réels
 bin.su.m=0o4755;bin.passwd.m=0o4755;bin.sudo.m=0o4755;bin.mount.m=0o4755;bin.chsh.m=0o4755;bin.chfn.m=0o4755;
 bin.write.m=0o2755;bin.write.g='tty';bin.wall.m=0o2755;bin.wall.g='tty';
 bin.egrep=L('grep');bin.sh=L('dash');bin.dash=X('dash');bin.vi=X('vi');bin.python3=X('python3');
 bin['VBoxClient']=X('VBoxClient');bin.synaptic=X('synaptic');bin.geany=X('geany');
 const sbin={};EXT_SBIN.forEach(n=>sbin[n]=X(n));
 const usr=D(0o755,'root','root',{
  bin:D(0o755,'root','root',bin),
  sbin:D(0o755,'root','root',sbin),
  lib:D(0o755,'root','root',{'os-release':F(0o644,'root','root','PRETTY_NAME="Debian GNU/Linux 13 (trixie)"\nNAME="Debian GNU/Linux"\nVERSION_ID="13"\nVERSION="13 (trixie)"\nVERSION_CODENAME=trixie\nID=debian\n'),x86_64_linux_gnu:D(0o755,'root','root')}),
  local:D(0o755,'root','root',{bin:D(0o755,'root','root'),sbin:D(0o755,'root','root'),share:D(0o755,'root','root',{'ca-certificates':D(0o755,'root','root')})}),
  share:D(0o755,'root','root',{applications:D(0o755,'root','root',{'thunar.desktop':F(0o644,'root','root','[Desktop Entry]\nName=Gestionnaire de fichiers Thunar\nExec=thunar %F\nIcon=org.xfce.thunar\nType=Application\n'),'xfce4-terminal.desktop':F(0o644,'root','root','[Desktop Entry]\nName=Terminal Xfce\nExec=xfce4-terminal\n'),'mousepad.desktop':F(0o644,'root','root','[Desktop Entry]\nName=Mousepad\n')}),doc:D(0o755,'root','root',{bash:D(0o755,'root','root')}),man:D(0o755,'root','root')}),
  include:D(0o755,'root','root'),src:D(0o755,'root','root')
 });
 const run={};
 'acpid.pid acpid.socket agetty.reload atd.pid crond.pid crond.reboot dhclient.pid initctl lightdm.pid motd.dynamic rpcbind.lock rsyslogd.pid sshd.pid utmp xtables.lock'.split(' ').forEach(n=>run[n]=F(0o644,'root','root','1234\n'));
 'alsa avahi-daemon blkid console-setup cryptsetup cups dbus initramfs lightdm lock log mount network NetworkManager plymouth sendsigs.omit.d shm sudo systemd tmpfiles.d udev udisks2 user'.split(' ').forEach(n=>run[n]=D(0o755,'root','root'));
 run.shm.m=0o1777;run.lock.m=0o1777;run.user.ch['1001']=D(0o700,ME,ME);
 const skel={'.bashrc':F(0o644,'root','root',BASHRC),'.profile':F(0o644,'root','root',PROFILE),'.bash_logout':F(0o644,'root','root',LOGOUT)};
 const etc=D(0o755,'root','root',{
  'adduser.conf':F(0o644,'root','root','# /etc/adduser.conf: `adduser\' configuration.\nDSHELL=/bin/bash\nDHOME=/home\nGROUPHOMES=no\nLETTERHOMES=no\nSKEL=/etc/skel\nFIRST_SYSTEM_UID=100\nLAST_SYSTEM_UID=999\nFIRST_UID=1000\nLAST_UID=59999\nUSERGROUPS=yes\nDIR_MODE=0700\n'),
  passwd:F(0o644,'root','root',''),group:F(0o644,'root','root',''),shadow:F(0o640,'root','shadow',''),gshadow:F(0o640,'root','shadow',''),
  hostname:F(0o644,'root','root','debian13-lycee\n'),hosts:F(0o644,'root','root','127.0.0.1\tlocalhost\n127.0.1.1\tdebian13-lycee\n::1\tlocalhost ip6-localhost ip6-loopback\n'),
  fstab:F(0o644,'root','root','# /etc/fstab: static file system information.\n# <file system> <mount point> <type> <options> <dump> <pass>\nUUID=3f1c-a1   /     ext4  errors=remount-ro 0 1\nUUID=77ab-09   none  swap  sw                0 0\n/dev/sr0       /media/cdrom0 udf,iso9660 user,noauto 0 0\n'),
  profile:F(0o644,'root','root','# /etc/profile: system-wide .profile file for the Bourne shell\nif [ "$(id -u)" -eq 0 ]; then\n  PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"\nelse\n  PATH="/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games"\nfi\nexport PATH\n'),
  'bash.bashrc':F(0o644,'root','root','# System-wide .bashrc file for interactive bash(1) shells.\n'),
  'login.defs':F(0o644,'root','root','MAIL_DIR        /var/mail\nPASS_MAX_DAYS   99999\nPASS_MIN_DAYS   0\nUID_MIN         1000\nUID_MAX         60000\nUMASK           002\nHOME_MODE       0700\nUSERGROUPS_ENAB yes\nENCRYPT_METHOD  YESCRYPT\n'),
  sudoers:F(0o440,'root','root','root\tALL=(ALL:ALL) ALL\n%sudo\tALL=(ALL:ALL) ALL\n'),
  'resolv.conf':F(0o644,'root','root','nameserver 10.0.2.3\n'),timezone:F(0o644,'root','root','Europe/Paris\n'),
  issue:F(0o644,'root','root','Debian GNU/Linux 13 \\n \\l\n'),motd:F(0o644,'root','root','The programs included with the Debian GNU/Linux system are free software.\n'),
  'os-release':L('../usr/lib/os-release'),localtime:L('/usr/share/zoneinfo/Europe/Paris'),mtab:L('../proc/self/mounts'),
  skel:D(0o755,'root','root',skel),
  default:D(0o755,'root','root',{useradd:F(0o644,'root','root','# Default values for useradd(8)\nSHELL=/bin/sh\n# GROUP=100\n# HOME=/home\n# INACTIVE=-1\n# EXPIRE=\n# SKEL=/etc/skel\n# CREATE_MAIL_SPOOL=no\n'),locale:F(0o644,'root','root','LANG=fr_FR.UTF-8\n'),keyboard:F(0o644,'root','root','XKBLAYOUT="fr"\n')}),
  apt:D(0o755,'root','root',{'sources.list':F(0o644,'root','root','deb http://deb.debian.org/debian/ trixie main non-free-firmware\ndeb http://security.debian.org/debian-security trixie-security main non-free-firmware\ndeb http://deb.debian.org/debian/ trixie-updates main non-free-firmware\n')}),
  network:D(0o755,'root','root',{interfaces:F(0o644,'root','root','auto lo\niface lo inet loopback\n')}),
  ssh:D(0o755,'root','root',{sshd_config:F(0o644,'root','root','#Port 22\nPermitRootLogin prohibit-password\n')}),
  xfce4:D(0o755,'root','root',{xfconf:D(0o755,'root','root'),'xinitrc':F(0o755,'root','root','#!/bin/sh\n')}),
  systemd:D(0o755,'root','root'),'ca-certificates.conf':F(0o644,'root','root',''),crontab:F(0o644,'root','root','SHELL=/bin/sh\n'),
  'shells':F(0o644,'root','root','# /etc/shells: valid login shells\n/bin/sh\n/usr/bin/sh\n/bin/bash\n/usr/bin/bash\n/bin/dash\n/usr/bin/dash\n')
 });
 const tp={
  'cigale.txt':F(0o664,ME,ME,CIGALE),'annuaire.txt':F(0o664,ME,ME,ANNUAIRE),
  'debut.txt':F(0o664,ME,ME,"1ère ligne de debut.txt\n1 2 3 4 5"),'fin.txt':F(0o664,ME,ME,"6 7 8 9 10\nDernière ligne de fin.txt"),
  'sorties.cxx':F(0o664,ME,ME,SORTIES_CXX),'sorties':Object.assign(F(0o664,ME,ME,'\x7fELF binaire compilé de sorties.cxx'),{bin:'sorties'}),
  'des_lignes.txt':F(0o664,ME,ME,Array.from({length:30},(_,i)=>i+1).join('\n')+'\n')
 };
 const home=(u)=>D(0o700,u,u,{
  '.bashrc':F(0o644,u,u,BASHRC),'.profile':F(0o644,u,u,PROFILE),'.bash_logout':F(0o644,u,u,LOGOUT),'.bash_history':F(0o600,u,u,''),
  Bureau:D(0o755,u,u),Documents:D(0o755,u,u),'Images':D(0o755,u,u),'Musique':D(0o755,u,u),'Public':D(0o755,u,u),'Modèles':D(0o755,u,u),'Téléchargements':D(0o755,u,u),'Vidéos':D(0o755,u,u)
 });
 const hMe=home(ME);hMe.ch.tp=D(0o775,ME,ME,tp);
 const dev=D(0o755,'root','root',{
  null:C(0o666,'root','root',1,3),zero:C(0o666,'root','root',1,5),random:C(0o666,'root','root',1,8),urandom:C(0o666,'root','root',1,9),
  tty:C(0o666,'root','tty',5,0),console:C(0o600,'root','root',5,1),ptmx:C(0o666,'root','tty',5,2),
  sda:B(0o660,'root','disk',8,0),sda1:B(0o660,'root','disk',8,1),sda2:B(0o660,'root','disk',8,2),sda5:B(0o660,'root','disk',8,5),sr0:B(0o660,'root','cdrom',11,0),
  pts:D(0o755,'root','root',{'0':C(0o620,ME,'tty',136,0),'1':C(0o620,ME,'tty',136,1),ptmx:C(0o000,'root','root',5,2)}),
  input:D(0o755,'root','root',{mouse0:C(0o660,'root','input',13,32)}),
  shm:D(0o1777,'root','root'),cdrom:L('sr0'),stdin:L('/proc/self/fd/0'),stdout:L('/proc/self/fd/1'),stderr:L('/proc/self/fd/2')
 });
 for(let i=0;i<=7;i++)dev.ch['tty'+i]=C(i===7?0o620:0o620,'root','tty',4,i);
 const root=D(0o755,'root','root',{
  bin:L('usr/bin'),sbin:L('usr/sbin'),lib:L('usr/lib'),lib64:L('usr/lib64'),
  boot:D(0o755,'root','root',{'vmlinuz-6.12.48-amd64':F(0o644,'root','root','noyau'),'initrd.img-6.12.48-amd64':F(0o644,'root','root',''),grub:D(0o755,'root','root')}),
  dev,etc,home:D(0o755,'root','root',{[ME]:hMe,eleve:home('eleve')}),
  media:D(0o755,'root','root',{cdrom0:D(0o755,'root','root'),cdrom:L('cdrom0'),sf_partage:D(0o770,'root','vboxsf',{'cigale.txt':F(0o770,'root','vboxsf',CIGALE),'annuaire.txt':F(0o770,'root','vboxsf',ANNUAIRE)})}),
  mnt:D(0o755,'root','root'),opt:D(0o755,'root','root',{VBoxGuestAdditions:D(0o755,'root','root')}),
  proc:D(0o555,'root','root',{cpuinfo:F(0o444,'root','root','processor\t: 0\nmodel name\t: Intel(R) Core(TM) i5\n'),meminfo:F(0o444,'root','root','MemTotal:        4028524 kB\nMemFree:         2311856 kB\n'),partitions:F(0o444,'root','root','major minor  #blocks  name\n\n   8        0   20971520 sda\n   8        1   19921920 sda1\n   8        2          1 sda2\n   8        5    1046528 sda5\n  11        0    1048575 sr0\n'),version:F(0o444,'root','root','Linux version 6.12.48-amd64 (debian-kernel@lists.debian.org) gcc 14\n'),uptime:F(0o444,'root','root','5321.44 9876.10\n')}),
  root:D(0o700,'root','root',{'.bashrc':F(0o644,'root','root',BASHRC),'.profile':F(0o644,'root','root',PROFILE)}),
  run:D(0o755,'root','root',run),srv:D(0o755,'root','root'),sys:D(0o555,'root','root',{block:D(0o755,'root','root'),class:D(0o755,'root','root')}),
  tmp:D(0o1777,'root','root'),usr,
  var:D(0o755,'root','root',{cache:D(0o755,'root','root',{apt:D(0o755,'root','root',{'pkgcache.bin':F(0o644,'root','root','x'.repeat(4000)),'srcpkgcache.bin':F(0o644,'root','root','x'.repeat(3900)),archives:D(0o755,'root','root',{partial:D(0o700,'_apt','root'),lock:F(0o640,'root','root','')})}),man:D(0o755,'man','man'),debconf:D(0o755,'root','root')}),log:D(0o755,'root','root',{syslog:F(0o640,'root','adm','Nov 26 17:00:01 debian13-lycee CRON[812]: session opened\n'),'auth.log':F(0o640,'root','adm',''),'dpkg.log':F(0o644,'root','root',''),apt:D(0o755,'root','root')}),mail:D(0o2775,'root','mail'),tmp:D(0o1777,'root','root'),lib:D(0o755,'root','root'),spool:D(0o755,'root','root')}),
  'vmlinuz':L('boot/vmlinuz-6.12.48-amd64'),'initrd.img':L('boot/initrd.img-6.12.48-amd64'),'lost+found':D(0o700,'root','root')
 });
 const users={
  root:{uid:0,gid:0,gecos:'root',home:'/root',shell:'/bin/bash',pw:'root',lock:false},
  daemon:{uid:1,gid:1,gecos:'daemon',home:'/usr/sbin',shell:'/usr/sbin/nologin',pw:'*'},
  bin:{uid:2,gid:2,gecos:'bin',home:'/bin',shell:'/usr/sbin/nologin',pw:'*'},
  sys:{uid:3,gid:3,gecos:'sys',home:'/dev',shell:'/usr/sbin/nologin',pw:'*'},
  man:{uid:6,gid:12,gecos:'man',home:'/var/cache/man',shell:'/usr/sbin/nologin',pw:'*'},
  'www-data':{uid:33,gid:33,gecos:'www-data',home:'/var/www',shell:'/usr/sbin/nologin',pw:'*'},
  nobody:{uid:65534,gid:65534,gecos:'nobody',home:'/nonexistent',shell:'/usr/sbin/nologin',pw:'*'},
  _apt:{uid:42,gid:65534,gecos:'',home:'/nonexistent',shell:'/usr/sbin/nologin',pw:'*'},
  lightdm:{uid:110,gid:118,gecos:'Light Display Manager',home:'/var/lib/lightdm',shell:'/bin/false',pw:'*'},
  eleve:{uid:1000,gid:1000,gecos:'eleve,,,',home:'/home/eleve',shell:'/bin/bash',pw:'eleve'},
  [ME]:{uid:1001,gid:1001,gecos:'user,,,',home:'/home/'+ME,shell:'/bin/bash',pw:ME}
 };
 const groups={root:{gid:0,m:[]},daemon:{gid:1,m:[]},bin:{gid:2,m:[]},sys:{gid:3,m:[]},adm:{gid:4,m:[]},tty:{gid:5,m:[]},disk:{gid:6,m:[]},
  mail:{gid:8,m:[]},man:{gid:12,m:[]},cdrom:{gid:24,m:['eleve',ME]},sudo:{gid:27,m:[]},audio:{gid:29,m:['eleve',ME]},'www-data':{gid:33,m:[]},
  shadow:{gid:42,m:[]},users:{gid:100,m:[]},input:{gid:101,m:[]},lightdm:{gid:118,m:[]},vboxsf:{gid:997,m:['eleve']},nogroup:{gid:65534,m:[]},
  eleve:{gid:1000,m:[]},[ME]:{gid:1001,m:[]}};
 return {fs:root,users,groups,stack:[{user:ME,cwd:'/home/'+ME,oldpwd:'/home/'+ME,env:baseEnv(ME,'/home/'+ME,false),umask:0o002,login:true}],
  history:[],aliases:{ls:'ls --color=auto',grep:'grep --color=auto'},shopt:{extglob:false,failglob:false,dotglob:false,nocaseglob:false},
  mesg:true,last:0,tty:'/dev/pts/0',me:ME};
}
function baseEnv(user,home,root){
 return {HOME:home,USER:user,LOGNAME:user,SHELL:'/bin/bash',PWD:home,LANG:'fr_FR.UTF-8',TERM:'xterm-256color',
  PATH:root?'/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin':'/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games',
  HOSTNAME:'debian13-lycee',PS1:'\\u@\\h:\\w\\$ ',IFS:' \t\n',HISTSIZE:'1000',OLDPWD:home,BASH_VERSION:'5.2.37(1)-release',SHLVL:'1',LC_COLLATE:''};
}
const cur=()=>S.stack[S.stack.length-1];
const me=()=>cur().user;
const isRoot=()=>S.users[me()]&&S.users[me()].uid===0;

/* ---------- chemins ---------- */
function norm(p,base){
 let segs=p.startsWith('/')?[]:(base||cur().cwd).split('/').filter(Boolean);
 for(const s of p.split('/')){if(!s||s==='.')continue;if(s==='..')segs.pop();else segs.push(s);}
 return '/'+segs.join('/');
}
// renvoie {n,path,parent,name} en suivant les liens (sauf le dernier si nofollow)
function lookup(p,nofollow,depth){
 depth=depth||0;if(depth>20)return null;
 const abs=norm(p);const segs=abs.split('/').filter(Boolean);
 let n=S.fs,path='';
 for(let i=0;i<segs.length;i++){
  if(n.t!=='d')return null;
  const nx=n.ch[segs[i]];if(!nx)return {n:null,parentNode:n,parentPath:path||'/',name:segs[i],path:path+'/'+segs[i],missingAt:i,last:i===segs.length-1};
  const pth=path+'/'+segs[i];
  if(nx.t==='l'&&!(nofollow&&i===segs.length-1)){
   const tgt=nx.to.startsWith('/')?nx.to:(path||'/')+'/'+nx.to;
   const r=lookup(norm(tgt,'/')+'/'+segs.slice(i+1).join('/'),nofollow,depth+1);return r;
  }
  if(i<segs.length-1&&nx.t==='d'&&!can(nx,1)){return {denied:true,path:pth};}
  n=nx;path=pth;
 }
 return {n,path:path||'/',parentNode:null,name:segs[segs.length-1]||'/'};
}
function get(p,nofollow){const r=lookup(p,nofollow);return r&&!r.denied?r.n:null;}
function parentOf(p){const a=norm(p);const i=a.lastIndexOf('/');return {dir:a.slice(0,i)||'/',name:a.slice(i+1)};}
function userGroups(u){const U=S.users[u];if(!U)return [];const prim=Object.keys(S.groups).find(g=>S.groups[g].gid===U.gid);
 return [prim,...Object.keys(S.groups).filter(g=>g!==prim&&S.groups[g].m.includes(u))].filter(Boolean);}
function effGroups(){return cur().groups||userGroups(me());}
// bit: 4 r 2 w 1 x
function can(n,bit){
 if(isRoot()){if(bit===1&&n.t!=='d')return (n.m&0o111)!==0;return true;}
 const u=me();
 if(n.u===u)return ((n.m>>6)&bit)!==0;
 if(effGroups().includes(n.g))return ((n.m>>3)&bit)!==0;
 return (n.m&bit)!==0;
}
function nameOfGid(gid){return Object.keys(S.groups).find(g=>S.groups[g].gid===gid)||String(gid);}

/* ---------- fichiers générés ---------- */
function genFile(path){
 if(path==='/etc/passwd')return Object.entries(S.users).map(([n,u])=>`${n}:x:${u.uid}:${u.gid}:${u.gecos}:${u.home}:${u.shell}`).join('\n')+'\n';
 if(path==='/etc/group')return Object.entries(S.groups).map(([n,g])=>`${n}:x:${g.gid}:${g.m.join(',')}`).join('\n')+'\n';
 if(path==='/etc/shadow')return Object.entries(S.users).map(([n,u])=>`${n}:${u.pw==='*'?'*':(u.lock?'!':'')+(u.pw===''?'':'$y$j9T$'+hash(n+u.pw))}:20418:0:99999:7:::`).join('\n')+'\n';
 if(path==='/etc/gshadow')return Object.keys(S.groups).map(n=>`${n}:*::${S.groups[n].m.join(',')}`).join('\n')+'\n';
 return null;
}
function hash(s){let h=5381;for(const c of s)h=((h*33)^c.charCodeAt(0))>>>0;let o='';const A='./0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz';for(let i=0;i<30;i++){o+=A[h%64];h=(h*1103515245+12345)>>>0;}return o;}
function content(n,path){const g=genFile(path);return g!==null?g:(n.c||'');}
function size(n,path){if(n.bin&&n.t==='f'&&n.c.startsWith('\x7fELF'))return 14000+hashN(n.bin)%150000;if(n.t==='d')return 4096;if(n.t==='l')return n.to.length;if(n.t==='c'||n.t==='b')return 0;return new TextEncoder().encode(content(n,path)).length;}

/* ---------- tokenisation ---------- */
// mot = [{s,q}] q:0 non protégé,1 '...',2 "..."
function preHistory(line){
 // expansion de !! et !n hors quotes simples
 let out='',q=0,changed=false;
 for(let i=0;i<line.length;i++){
  const c=line[i];
  if(c==='\\'&&q!==1){out+=c+(line[i+1]||'');i++;continue;}
  if(c==="'"&&q!==2){q=q===1?0:1;out+=c;continue;}
  if(c==='"'&&q!==1){q=q===2?0:2;out+=c;continue;}
  if(c==='!'&&q!==1){
   if(line[i+1]==='!'){if(!S.history.length)throw {err:'-bash: !!: event not found'};out+=S.history[S.history.length-1];i++;changed=true;continue;}
   const m=line.slice(i+1).match(/^(-?\d+)/);
   if(m){const k=+m[1];const h=k<0?S.history[S.history.length+k]:S.history[k-1];if(h===undefined)throw {err:'-bash: !'+m[1]+': event not found'};out+=h;i+=m[1].length;changed=true;continue;}
   const m2=line.slice(i+1).match(/^([A-Za-z][\w.-]*)/);
   if(m2){const h=[...S.history].reverse().find(x=>x.startsWith(m2[1]));if(!h)throw {err:'-bash: !'+m2[1]+': event not found'};out+=h;i+=m2[1].length;changed=true;continue;}
  }
  out+=c;
 }
 return {line:out,changed};
}
function tokenize(line){
 const toks=[];let w=null,i=0;
 const push=(s,q)=>{if(!w)w=[];const l=w[w.length-1];if(l&&l.q===q&&q===0&&!s.startsWith('$(')&&!l.s.startsWith('$(')&&!l.s.endsWith(')')&&s!=='')l.s+=s;else w.push({s,q});};
 const end=()=>{if(w){toks.push({w});w=null;}};
 while(i<line.length){
  const c=line[i];
  if(c===' '||c==='\t'){end();i++;continue;}
  if(c==='#'&&!w){break;}
  if(c==='\\'){if(i+1<line.length)push(line[i+1],1);i+=2;continue;}
  if(c==="'"){const j=line.indexOf("'",i+1);if(j<0)throw {err:"-bash: erreur de syntaxe : fin de fichier prématurée lors de la recherche du « ' » correspondant",open:"'"};push(line.slice(i+1,j),1);if(i+1===j)push('',1);i=j+1;continue;}
  if(c==='"'){let j=i+1,s='';
   while(j<line.length&&line[j]!=='"'){
    if(line[j]==='\\'&&'"\\$`\n'.includes(line[j+1])){s+=line[j+1]==='$'||line[j+1]==='`'?'\u0000'+line[j+1]:line[j+1];j+=2;continue;}
    if(line[j]==='$'&&line[j+1]==='('){let d=1,k=j+2;while(k<line.length&&d){if(line[k]==='(')d++;else if(line[k]===')')d--;k++;}s+=line.slice(j,k);j=k;continue;}
    s+=line[j];j++;}
   if(j>=line.length)throw {err:'-bash: erreur de syntaxe : fin de fichier prématurée lors de la recherche du « " » correspondant',open:'"'};
   push(s,2);if(s==='')push('',2);i=j+1;continue;}
  if(c==='$'&&line[i+1]==='('){let d=1,k=i+2;while(k<line.length&&d){if(line[k]==='(')d++;else if(line[k]===')')d--;k++;}push(line.slice(i,k),0);i=k;continue;}
  if(c==='`'){const j=line.indexOf('`',i+1);if(j<0)throw {err:'-bash: erreur de syntaxe : « ` » non fermé'};push('$('+line.slice(i+1,j)+')',0);i=j+1;continue;}
  if(S.shopt.extglob&&'!@+*?'.includes(c)&&line[i+1]==='('){let d=1,k=i+2;while(k<line.length&&d){if(line[k]==='(')d++;else if(line[k]===')')d--;k++;}push(line.slice(i,k),0);i=k;continue;}
  // opérateurs
  {const m=line.slice(i).match(/^(\d)>&(\d)/);if(m&&!w){end();toks.push({op:m[0]});i+=m[0].length;continue;}}
  const ops=['&>>','2>>','&&','||','>>','<<','2>&1','1>&2','>&2','2>','1>','&>','>&','>|','<','>','|',';','&'];
  let op=null;
  for(const o of ops){if(line.startsWith(o,i)){
   if((o==='2>'||o==='1>'||o==='2>>'||o==='2>&1'||o==='1>&2')&&w)continue; // "a2>" n'est pas une redirection
   op=o;break;}}
  if(!op){const m=line.slice(i).match(/^(\d)>&(\d)/);if(m&&!w){op=m[0];}}
  if(op){end();toks.push({op});i+=op.length;continue;}
  push(c,0);i++;
 }
 end();return toks;
}
function wordText(w){return w.map(p=>p.s).join('');}

/* ---------- expansions ---------- */
function braceExpand(str){
 // str non protégé ; renvoie liste
 let depth=0,start=-1;
 for(let i=0;i<str.length;i++){
  if(str[i]==='{'){if(depth===0)start=i;depth++;}
  else if(str[i]==='}'&&depth){depth--;if(depth===0){
   const inner=str.slice(start+1,i),pre=str.slice(0,start),post=str.slice(i+1);
   const parts=[];let d=0,last=0;
   for(let k=0;k<inner.length;k++){if(inner[k]==='{')d++;else if(inner[k]==='}')d--;else if(inner[k]===','&&d===0){parts.push(inner.slice(last,k));last=k+1;}}
   parts.push(inner.slice(last));
   let items=null;
   if(parts.length>1)items=parts;
   else{const m=inner.match(/^(-?\d+)\.\.(-?\d+)(?:\.\.(\d+))?$/)||inner.match(/^([A-Za-z])\.\.([A-Za-z])$/);
    if(m){items=[];if(/\d/.test(m[1])){let a=+m[1],b=+m[2],st=+(m[3]||1);const dir=a<=b?1:-1;for(let x=a;dir>0?x<=b:x>=b;x+=dir*st)items.push(String(x));}
     else{let a=m[1].charCodeAt(0),b=m[2].charCodeAt(0);const dir=a<=b?1:-1;for(let x=a;dir>0?x<=b:x>=b;x+=dir)items.push(String.fromCharCode(x));}}}
   if(!items){const rest=braceExpand(post);return rest.map(r=>pre+'{'+inner+'}'+r);}
   const out=[];for(const it of items)for(const e of braceExpand(pre+it+post))out.push(e);return out;
  }}
 }
 return [str];
}
function varValue(name){
 if(name==='?')return String(S.last);if(name==='$')return '4242';if(name==='#')return '0';if(name==='0')return 'bash';if(name==='-')return 'himBHs';
 if(name==='RANDOM')return String(Math.floor(Math.random()*32768));
 if(name==='UID')return String(S.users[me()].uid);if(name==='PWD')return cur().cwd;if(name==='OLDPWD')return cur().oldpwd;
 const v=cur().env[name];return v===undefined?'':v;
}
function expandVars(s,ctx){
 let out='';
 for(let i=0;i<s.length;i++){
  const c=s[i];
  if(c==='\u0000'){out+=s[i+1];i++;continue;}
  if(c==='$'){
   if(s[i+1]==='('){
    if(s[i+2]==='('){let d=1,k=i+3;while(k<s.length&&d){if(s[k]==='(')d++;else if(s[k]===')')d--;k++;}const expr=s.slice(i+3,k-1).replace(/\)$/,'');out+=arith(expr);i=k;continue;}
    let d=1,k=i+2;while(k<s.length&&d){if(s[k]==='(')d++;else if(s[k]===')')d--;k++;}
    const sub=s.slice(i+2,k-1);out+=cmdSubst(sub,ctx);i=k-1;continue;}
   if(s[i+1]==='{'){const j=s.indexOf('}',i);const nm=s.slice(i+2,j);
    if(nm.startsWith('#'))out+=String(varValue(nm.slice(1)).length);else out+=varValue(nm);i=j;continue;}
   const m=s.slice(i+1).match(/^([A-Za-z_]\w*|[?$#0\-])/);
   if(m){out+=varValue(m[1]);i+=m[1].length;continue;}
  }
  out+=c;
 }
 return out;
}
function arith(e){e=e.replace(/[A-Za-z_]\w*/g,v=>varValue(v)||'0');if(!/^[\d\s+\-*/%()]*$/.test(e))return '0';try{return String(Math.trunc(Function('return ('+e+')')()));}catch(x){return '0';}}
function cmdSubst(sub,ctx){
 const r=execLine(sub,{capture:true,depth:(ctx&&ctx.depth||0)+1,answers:ctx&&ctx.answers});
 if(r.err&&ctx&&ctx.errs)ctx.errs.push(...r.err);
 return r.out.replace(/\n+$/,'');
}
function globToRe(pat){
 // pat: [{s,q}] ; seuls les caractères q=0 sont spéciaux
 let re='',i=0;const flat=[];pat.forEach(p=>{for(const ch of p.s)flat.push({c:ch,q:p.q});});
 let special=false;
 while(i<flat.length){
  const {c,q}=flat[i];
  if(q){re+=c.replace(/[.*+?^${}()|[\]\\\/]/g,'\\$&');i++;continue;}
  if(c==='*'){re+='[^/]*';special=true;i++;continue;}
  if(c==='?'){re+='[^/]';special=true;i++;continue;}
  if(c==='['){
   let j=i+1,neg=false;if(j<flat.length&&(flat[j].c==='^'||flat[j].c==='!')&&!flat[j].q){neg=true;j++;}
   let set='';let first=true;
   while(j<flat.length&&(first||flat[j].c!==']'||flat[j].q)){let ch=flat[j].c;set+=(ch==='\\'||ch===']'||ch==='^')?'\\'+ch:ch;first=false;j++;}
   if(j<flat.length){re+='['+(neg?'^':'')+set+']';special=true;i=j+1;continue;}
   re+='\\[';i++;continue;
  }
  // extglob
  if(S.shopt.extglob&&'!@+*?'.includes(c)&&flat[i+1]&&flat[i+1].c==='('&&!flat[i+1].q){
   let d=1,k=i+2,inner='';while(k<flat.length&&d){if(flat[k].c==='(')d++;else if(flat[k].c===')'){d--;if(!d)break;}inner+=flat[k].c;k++;}
   const alts=inner.split('|').map(a=>globToRe([{s:a,q:0}]).re);
   const grp='(?:'+alts.join('|')+')';
   if(c==='!'){const rest=globToRe(flat.slice(k+1).map(x=>({s:x.c,q:x.q})));return {re:re+'(?!'+grp+rest.re+'$)[^/]*'+'',special:true,neg:{pre:re,grp,rest:rest.re}};}
   re+=grp+({'@':'','+':'+','*':'*','?':'?'}[c]);special=true;i=k+1;continue;
  }
  re+=c.replace(/[.*+?^${}()|[\]\\\/]/g,'\\$&');i++;
 }
 return {re,special};
}
function globExpand(word){
 // découpe par /
 const text=wordText(word);
 const hasSpecial=word.some(p=>p.q===0&&/[*?[]|[!@+*?]\(/.test(p.s));
 if(!hasSpecial)return null;
 // reconstituer composants avec info de quote
 const comps=[[]];
 for(const p of word){let buf='';for(const ch of p.s){if(ch==='/'){if(buf)comps[comps.length-1].push({s:buf,q:p.q});buf='';comps.push([]);}else buf+=ch;}if(buf||p.s==='')comps[comps.length-1].push({s:buf,q:p.q});}
 const absolute=text.startsWith('/');
 let bases=[absolute?'/':''];
 const parts=comps.filter((c,i)=>!(i===0&&absolute&&c.length===0));
 for(let ci=0;ci<parts.length;ci++){
  const comp=parts[ci];if(!comp.length){bases=bases.map(b=>b+'/');continue;}
  const g=globToRe(comp);const ctext=comp.map(p=>p.s).join('');
  const next=[];
  for(const b of bases){
   if(!g.special){next.push(b+(b&&!b.endsWith('/')?'/':'')+ctext);continue;}
   const dirp=b===''?'.':b;const dn=get(dirp);
   if(!dn||dn.t!=='d'||!can(dn,4))continue;
   const flags=S.shopt.nocaseglob?'i':'';
   let names=Object.keys(dn.ch);
   const showHidden=ctext.startsWith('.')||S.shopt.dotglob;
   if(ctext.startsWith('.'))names=['.','..',...names];
   let re;try{re=new RegExp('^'+g.re+'$',flags);}catch(e){continue;}
   names.filter(n=>(showHidden||!n.startsWith('.'))&&re.test(n)).sort(collate).forEach(n=>next.push(b+(b&&!b.endsWith('/')?'/':'')+n));
  }
  bases=next;
 }
 return bases.length?bases:[];
}
function collate(a,b){
 if(cur().env.LC_COLLATE==='C')return a<b?-1:a>b?1:0;
 const k=s=>s.replace(/^\.+/,'').replace(/[._-]/g,'');
 return k(a).localeCompare(k(b),'fr',{sensitivity:'base'})||a.localeCompare(b,'fr');
}
function expandWord(w,ctx){
 // 1. accolades (si non protégées)
 let variants=[w];
 if(w.some(p=>p.q===0&&p.s.includes('{'))){
  // on expanse sur le texte avec marqueurs de quote
  const enc=w.map(p=>p.q?p.s.replace(/[{},.]/g,c=>'\u0001'+c):p.s).join('');
  const exp=braceExpand(enc);
  if(exp.length>1||exp[0]!==enc)variants=exp.map(e=>{const parts=[];let buf='',bq=0;for(let i=0;i<e.length;i++){if(e[i]==='\u0001'){if(buf)parts.push({s:buf,q:0});buf='';parts.push({s:e[i+1],q:1});i++;}else buf+=e[i];}if(buf||!parts.length)parts.push({s:buf,q:0});return parts;});
 }
 const out=[];
 for(let v of variants){
  // 2. tilde
  if(v[0]&&v[0].q===0&&v[0].s.startsWith('~')){
   const m=v[0].s.match(/^~([^/]*)/);const nm=m[1];
   let rep=null;if(nm==='')rep=cur().env.HOME;else if(nm==='+')rep=cur().cwd;else if(nm==='-')rep=cur().oldpwd;else if(S.users[nm])rep=S.users[nm].home;
   if(rep!==null&&!(v[1]&&v[1].q&&!v[0].s.slice(m[0].length)&&false))v=[{s:rep,q:1},{s:v[0].s.slice(m[0].length),q:0},...v.slice(1)];
  }
  // 3. variables / substitutions
  let split=false;
  v=v.map(p=>{if(p.q===1)return p;if(p.s.includes('$')||p.s.includes('\u0000')){const s=expandVars(p.s,ctx);if(p.q===0&&s!==p.s)split=true;return {s,q:p.q===0?(s!==p.s?3:0):2};}return p;});
  // 3b. découpage en mots des résultats non protégés
  let words=[v];
  if(split){
   words=[[]];
   for(const p of v){if(p.q!==3){words[words.length-1].push(p);continue;}
    const pieces=p.s.split(/[ \t\n]+/);
    pieces.forEach((pc,i)=>{if(i>0)words.push([]);if(pc)words[words.length-1].push({s:pc,q:0});});}
   words=words.filter(x=>x.length);
  }
  for(const ww of words){
   const g=globExpand(ww.map(p=>({s:p.s,q:p.q===3?0:p.q})));
   if(g&&g.length)out.push(...g);
   else if(g&&!g.length&&S.shopt.failglob)throw {err:'-bash: aucune correspondance : '+wordText(ww)};
   else out.push(wordText(ww));
  }
 }
 return out;
}

/* ---------- analyse ---------- */
function parse(toks){
 // liste de {pipe:[cmd], op} ; cmd={words:[w], redirs:[{op,target}]}
 const list=[];let pipe=[],c={words:[],redirs:[],assigns:[]};
 const flushCmd=()=>{pipe.push(c);c={words:[],redirs:[],assigns:[]};};
 for(let i=0;i<toks.length;i++){
  const t=toks[i];
  if(t.w){
   if(!c.words.length&&/^[A-Za-z_]\w*=/.test(wordText(t.w))&&t.w[0].q===0){c.assigns.push(t.w);continue;}
   c.words.push(t.w);continue;}
  const op=t.op;
  if(op==='|'){if(!c.words.length&&!c.assigns.length)throw {err:"-bash: erreur de syntaxe près du symbole inattendu « | »"};flushCmd();continue;}
  if(op===';'||op==='&&'||op==='||'||op==='&'){if(!c.words.length&&!c.redirs.length&&!c.assigns.length&&!pipe.length){if(op===';'&&!list.length)throw {err:"-bash: erreur de syntaxe près du symbole inattendu « ; »"};if(op!==';')throw {err:`-bash: erreur de syntaxe près du symbole inattendu « ${op} »`};continue;}flushCmd();list.push({pipe,op});pipe=[];continue;}
  if(op==='2>&1'||op==='1>&2'||op==='>&2'||/^\d>&\d$/.test(op)){c.redirs.push({op:op==='>&2'?'1>&2':op});continue;}
  const nx=toks[i+1];
  if(!nx||!nx.w)throw {err:`-bash: erreur de syntaxe près du symbole inattendu « ${nx?nx.op:'newline'} »`};
  i++;
  if(op==='<<'){c.redirs.push({op,delim:wordText(nx.w)});continue;}
  c.redirs.push({op,target:nx.w});
 }
 if(c.words.length||c.redirs.length||c.assigns.length)flushCmd();
 if(pipe.length)list.push({pipe,op:null});
 return list;
}

/* ---------- exécution ---------- */
let lastAnswersIdx=0;
function execLine(line,opts){
 opts=opts||{};
 const res={out:'',err:[],events:[],code:0};
 let toks;
 try{toks=tokenize(line);}catch(e){if(e.open&&!opts.capture&&!opts.noCont)throw new NeedAsk('> ',false,false,true);res.events.push({fd:2,s:e.err+'\n'});S.last=2;return finish(res,opts);}
 let list;try{list=parse(toks);}catch(e){res.events.push({fd:2,s:e.err+'\n'});S.last=2;return finish(res,opts);}
 const ctx={answers:opts.answers||[],ai:opts.aiRef||{i:0},depth:opts.depth||0,capture:opts.capture,ttyIn:opts.ttyIn};
 let skip=false;
 for(const item of list){
  if(!skip){
   const code=runPipe(item.pipe,ctx,res,opts);
   S.last=code;
  }
  if(item.op==='&&')skip=S.last!==0?true:false;
  else if(item.op==='||')skip=S.last===0;
  else skip=false;
  if(S.exitReq)break;
 }
 return finish(res,opts);
}
function finish(res,opts){
 if(opts.capture){res.out=res.events.filter(e=>e.fd===1).map(e=>e.s).join('');res.err=res.events.filter(e=>e.fd===2).map(e=>e.s);}
 return res;
}
function runPipe(pipe,ctx,res,opts){
 let input=null; // null = terminal
 let code=0;
 for(let k=0;k<pipe.length;k++){
  const cmd=pipe[k];const last=k===pipe.length-1;
  const ev=[];
  const io={stdin:input,stdinTTY:input===null,stdoutTTY:last&&!opts.capture,events:ev};
  // redirections
  let fds={1:last?(opts.capture?'cap':'tty'):'pipe',2:'tty'};
  let fail=false;
  const errs=[];
  ctx.errs=errs;
  let args;
  try{
   // affectations
   const assigns=cmd.assigns.map(w=>{const t=wordText(w);const i=t.indexOf('=');return [t.slice(0,i),expandWord([{s:t.slice(i+1),q:2}],ctx).join(' ')];});
   args=[];for(const w of cmd.words)args.push(...expandWord(w,ctx));
   if(!args.length&&assigns.length){assigns.forEach(([k,v])=>{cur().env[k]=v;});}
   for(const r of cmd.redirs){
    if(r.op==='<<'){
     if(ctx.heredoc===undefined){throw {heredocNeed:true,delim:r.delim};}
     io.stdin=ctx.heredoc;io.stdinTTY=false;continue;}
    if(r.op==='2>&1'){fds[2]=fds[1];continue;}
    if(r.op==='1>&2'){fds[1]=fds[2];continue;}
    if(/^\d>&\d$/.test(r.op)){const a=r.op[0],b=r.op[3];fds[a]=fds[b]===undefined?'tty':fds[b];continue;}
    const tg=expandWord(r.target,ctx);
    if(tg.length!==1){errs.push(`-bash: ${wordText(r.target)} : redirection ambiguë`);fail=true;break;}
    const t=tg[0];
    if(r.op==='<'){const n=get(t);
     if(!n){errs.push(`-bash: ${t}: Aucun fichier ou dossier de ce type`);fail=true;break;}
     if(!can(n,4)){errs.push(`-bash: ${t}: Permission non accordée`);fail=true;break;}
     if(n.t==='d'){errs.push(`-bash: ${t}: est un dossier`);fail=true;break;}
     io.stdin=readNode(n,norm(t));io.stdinTTY=(n.t==='c'&&/\/dev\/(pts\/|tty)/.test(norm(t)));if(io.stdinTTY)io.stdin=null;continue;}
    const append=r.op.includes('>>');
    const fh=openOut(t,append,errs);
    if(!fh){fail=true;break;}
    if(r.op==='>'||r.op==='1>'||r.op==='>>'||r.op==='>|')fds[1]=fh;
    else if(r.op==='2>'||r.op==='2>>')fds[2]=fh;
    else if(r.op==='&>'||r.op==='>&'||r.op==='&>>'){fds[1]=fh;fds[2]=fh;}
   }
  }catch(e){if(e instanceof NeedAsk||e instanceof ExitErr)throw e;if(e&&e.err){errs.push(e.err);fail=true;}else throw e;}
  errs.forEach(e=>route({fd:2,s:e+'\n'},{1:fds[1],2:'tty'},res));
  if(fail){code=1;input='';continue;}
  if(!args.length){input='';code=0;continue;}
  io.stdoutTTY=fds[1]==='tty';
  code=runCmd(args,io,ctx,cmd);
  // routage
  let pipeOut='';
  for(const e of ev){
   const dest=fds[e.fd];
   if(dest==='pipe'){pipeOut+=e.s;continue;}
   route(e,fds,res);
  }
  input=pipeOut;
 }
 return code;
}
function route(e,fds,res){
 const dest=fds[e.fd];
 if(dest==='tty'||dest===undefined||e.editor||e.clear){res.events.push(Object.assign({},e,{fd:e.fd===2?2:1}));return;}
 if(dest==='cap'){res.events.push({fd:1,s:e.s});return;}
 if(dest==='pipe'){res.events.push({fd:1,s:e.s});return;}
 if(dest.dev==='null')return;
 if(dest.dev==='tty'){res.events.push({fd:1,s:e.s,cls:dest.label?'other':''});if(dest.label)res.events[res.events.length-1].label=dest.label;return;}
 dest.n.c=(dest.n.c||'')+e.s;dest.n.mt=Date.now();
}
function openOut(t,append,errs){
 const p=norm(t);
 if(p==='/dev/null')return {dev:'null'};
 const n=get(p);
 if(n&&n.t==='c'){
  if(!can(n,2)){errs.push(`-bash: ${t}: Permission non accordée`);return null;}
  if(p===S.tty||p==='/dev/tty'||p==='/dev/stdout')return {dev:'tty'};
  if(p==='/dev/stderr')return {dev:'tty'};
  if(/\/dev\/(pts\/\d+|tty\d)/.test(p)){if(!S.mesg&&p!==S.tty&&false){}return {dev:'tty',label:p};}
  return {dev:'null'};
 }
 if(n&&n.t==='d'){errs.push(`-bash: ${t}: est un dossier`);return null;}
 if(n){if(!can(n,2)){errs.push(`-bash: ${t}: Permission non accordée`);return null;}if(!append)n.c='';n.mt=Date.now();return {n};}
 const pr=parentOf(p);const pn=get(pr.dir);
 if(!pn||pn.t!=='d'){errs.push(`-bash: ${t}: Aucun fichier ou dossier de ce type`);return null;}
 if(!can(pn,2)||!can(pn,1)){errs.push(`-bash: ${t}: Permission non accordée`);return null;}
 const nn=F(0o666&~cur().umask,me(),primaryGroup(pn),'');nn.mt=Date.now();pn.ch[pr.name]=nn;return {n:nn};
}
function primaryGroup(parentNode){if(parentNode&&(parentNode.m&0o2000))return parentNode.g;return nameOfGid(S.users[me()].gid);}
function readNode(n,path){if(path==='/dev/null'||path==='/dev/zero')return '';return content(n,path);}

/* ---------- utilitaires sortie ---------- */
function mkIO(io){
 return {
  out:(s,cls)=>io.events.push({fd:1,s:s.endsWith('\n')||s===''?s:s+'\n',cls}),
  raw:(s)=>io.events.push({fd:1,s}),
  err:(s)=>io.events.push({fd:2,s:s+'\n'}),
 };
}
function needStdin(io,ctx){
 if(!io.stdinTTY)return io.stdin||'';
 if(ctx.ttyIn!==undefined&&ctx.ttyIn!==null){const t=ctx.ttyIn;ctx.ttyIn=null;return t;}
 throw new NeedAsk('',false,true);
}
function ask(ctx,prompt,secret){
 if(ctx.ai.i<ctx.answers.length)return ctx.answers[ctx.ai.i++];
 throw new NeedAsk(prompt,secret);
}
function parseOpts(args,spec){
 // spec: lettres sans argument ; specArg: lettres avec argument (ex 'n:d:')
 const flags={},rest=[];let stop=false;
 const withArg=new Set((spec.match(/(\w):/g)||[]).map(x=>x[0]));
 for(let i=0;i<args.length;i++){
  const a=args[i];
  if(stop||a==='-'||!a.startsWith('-')||/^-\d/.test(a)&&!spec.includes('#')){rest.push(a);continue;}
  if(a==='--'){stop=true;continue;}
  if(a.startsWith('--')){const [k,v]=a.slice(2).split('=');if(v===undefined&&['home','shell','ingroup','gid','uid','output-delimiter','delimiter','fields','lines','bytes','mode','base-dir','home-dir','comment','groups'].includes(k)&&i+1<args.length){flags['--'+k]=args[++i];continue;}flags['--'+k]=v===undefined?true:v;continue;}
  for(let j=1;j<a.length;j++){const c=a[j];
   if(withArg.has(c)){flags[c]=a.slice(j+1)||args[++i];break;}
   flags[c]=(flags[c]||0)+1;}
 }
 return {f:flags,a:rest};
}
function fmtDate(t){const d=new Date(t);const old=(NOW-d)>15552000000;
 return `${String(d.getDate()).padStart(2)} ${MOIS[d.getMonth()].padEnd(5)} ${old?' '+d.getFullYear():String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')}`;}
function permStr(n){
 const t={d:'d',f:'-',l:'l',c:'c',b:'b',p:'p',s:'s'}[n.t];const m=n.m;
 const tri=(v,sp,ch)=>((v&4)?'r':'-')+((v&2)?'w':'-')+(sp?((v&1)?ch:ch.toUpperCase()):((v&1)?'x':'-'));
 return t+tri((m>>6)&7,m&0o4000,'s')+tri((m>>3)&7,m&0o2000,'s')+tri(m&7,m&0o1000,'t');
}
function human(b,si){const u=si?1000:1024;const U=['','K','M','G','T'];let i=0;let x=b;while(x>=u&&i<4){x/=u;i++;}return i?(x<10?x.toFixed(1).replace('.',','):Math.round(x))+U[i]:String(b);}
function cls(n){if(n.t==='d')return (n.m&0o1002)===0o1002?'dsticky':'dir';if(n.t==='l')return 'lnk';if(n.t==='c'||n.t==='b')return 'dev';if(n.m&0o4000)return 'suid';if(n.m&0o111)return 'exe';return '';}

/* ======================= COMMANDES ======================= */
const CMDS={};
const def=(names,fn)=>names.split(' ').forEach(n=>CMDS[n]=fn);

def('pwd',(a,o)=>{o.out(cur().cwd);return 0;});
def('cd',(a,o,io,ctx)=>{
 a=a.filter(x=>x!=='-L'&&x!=='-P');
 if(a.length>1){o.err('-bash: cd: trop d\'arguments');return 1;}
 let t=a[0];if(t===undefined)t=cur().env.HOME;
 if(t==='-'){t=cur().oldpwd;o.out(t);}
 const r=lookup(t);
 if(r&&r.denied){o.err(`-bash: cd: ${t}: Permission non accordée`);return 1;}
 if(!r||!r.n){o.err(`-bash: cd: ${t}: Aucun fichier ou dossier de ce type`);return 1;}
 if(r.n.t!=='d'){o.err(`-bash: cd: ${t}: N'est pas un dossier`);return 1;}
 if(!can(r.n,1)){o.err(`-bash: cd: ${t}: Permission non accordée`);return 1;}
 cur().oldpwd=cur().cwd;cur().env.OLDPWD=cur().cwd;
 // garder le chemin logique (via liens)
 cur().cwd=norm(t);if(get(cur().cwd)!==r.n)cur().cwd=r.path;cur().env.PWD=cur().cwd;return 0;
});
def('echo',(a,o)=>{
 let n=false,e=false,i=0;
 while(i<a.length&&/^-[neE]+$/.test(a[i])){if(a[i].includes('n'))n=true;if(a[i].includes('e'))e=true;if(a[i].includes('E'))e=false;i++;}
 let s=a.slice(i).join(' ');
 if(e){let stop=false;s=s.replace(/\\(0?[0-7]{1,3}|[abefnrtv\\c])/g,(m,x)=>{if(x==='c'){stop=true;return '\u0003';}return {a:'\x07',b:'\b',e:'\x1b',f:'\f',n:'\n',r:'\r',t:'\t',v:'\v','\\':'\\'}[x]||String.fromCharCode(parseInt(x,8));});
  if(stop){s=s.split('\u0003')[0];n=true;}}
 o.raw(s+(n?'':'\n'));return 0;
});
def('printf',(a,o)=>{if(!a.length){o.err('printf: utilisation : printf [-v var] format [arguments]');return 2;}
 let f=a[0],args=a.slice(1),out='';let guard=0;
 do{let k=0;out+=f.replace(/%(-?\d*)([sdif%])|\\(n|t|\\)/g,(m,w,t,esc)=>{if(esc)return {n:'\n',t:'\t','\\':'\\'}[esc];if(t==='%')return '%';let v=args.shift();if(v===undefined)v=t==='s'?'':'0';k++;if(t!=='s')v=String(parseInt(v)||0);if(w){const W=Math.abs(+w);v=+w<0?v.padEnd(W):v.padStart(W);}return v;});if(!k)break;}while(args.length&&++guard<50);
 o.raw(out);return 0;});
def('ls',(a,o,io)=>{
 const {f,a:t}=parseOpts(a,'');
 const L=f.l||f.n||f.g||f.o,all=f.a,A=f.A,dOnly=f.d,R=f.R,h=f.h,I=f.i,FF=f.F,one=f['1'];
 const color=f['--color']===true||f['--color']==='always'||(f['--color']==='auto'&&io.stdoutTTY);
 let targets=t.length?t:['.'];
 const files=[],dirs=[];let code=0;
 targets.forEach(x=>{const r=lookup(x,L||dOnly);
  if(r&&r.denied){o.err(`ls: impossible d'accéder à '${x}': Permission non accordée`);code=2;return;}
  if(!r||!r.n){o.err(`ls: impossible d'accéder à '${x}': Aucun fichier ou dossier de ce type`);code=2;return;}
  if(r.n.t==='d'&&!dOnly)dirs.push([x,r.n,r.path]);else files.push([x,r.n,norm(x)]);});
 const sortE=(arr)=>{
  if(f.U)return arr;
  if(f.S)arr.sort((p,q)=>size(q[1],q[2])-size(p[1],p[2])||collate(p[0],q[0]));
  else if(f.t||f.u)arr.sort((p,q)=>q[1].mt-p[1].mt||collate(p[0],q[0]));
  else arr.sort((p,q)=>collate(p[0],q[0]));
  if(f.r)arr.reverse();return arr;};
 const fmt=(entries,showTotal)=>{
  if(L){
   if(showTotal){const tot=entries.reduce((s,[n,x,p])=>s+(x.t==='d'?4:Math.ceil(size(x,p)/4096)*4),0);o.out('total '+(h?human(tot*1024):tot));}
   const w=entries.map(([nm,x,p])=>[String(x.t==='d'?(2+Object.values(x.ch).filter(c=>c.t==='d').length):1),f.n?String((S.users[x.u]||{uid:x.u}).uid):x.u,f.n?String((S.groups[x.g]||{gid:x.g}).gid):x.g,(x.t==='c'||x.t==='b')?x.maj+', '+x.min:(h?human(size(x,p)):String(size(x,p)))]);
   const mx=i=>Math.max(...w.map(r=>r[i].length));
   entries.forEach(([nm,x,p],k)=>{
    let line=(I?String(100000+hashN(p)).padStart(7)+' ':'')+permStr(x)+' '+w[k][0].padStart(mx(0))+' '+(f.g?'':w[k][1].padEnd(mx(1))+' ')+(f.o?'':w[k][2].padEnd(mx(2))+' ')+w[k][3].padStart(mx(3))+' '+fmtDate(x.mt)+' ';
    io.events.push({fd:1,s:line,cls:''});
    io.events.push({fd:1,s:nm+(FF?suffix(x):''),cls:color||io.stdoutTTY?cls(x):''});
    io.events.push({fd:1,s:(x.t==='l'?' -> '+x.to:'')+'\n'});
   });
  }else{
   if(io.stdoutTTY&&!one){
    if(!entries.length)return;
    entries.forEach(([nm,x,p],k)=>{io.events.push({fd:1,s:(I?String(100000+hashN(p))+' ':'')+(/[ '"*?$]/.test(nm)?"'"+nm+"'":nm)+(FF?suffix(x):''),cls:cls(x)});io.events.push({fd:1,s:k<entries.length-1?'  ':'\n'});});
   }else entries.forEach(([nm,x,p])=>o.out((I?String(100000+hashN(p))+' ':'')+nm+(FF?suffix(x):'')));
  }};
 sortE(files);fmt(files,false);
 sortE(dirs);
 const showDir=(name,n,path,header)=>{
  if(!can(n,4)){o.err(`ls: impossible d'ouvrir le répertoire '${name}': Permission non accordée`);code=2;return;}
  if(header)o.out(name+' :');
  let ent=Object.entries(n.ch).map(([k,v])=>[k,v,(path==='/'?'':path)+'/'+k]);
  if(!(all||A||S.shopt.dotglob))ent=ent.filter(e=>!e[0].startsWith('.'));
  if(all){const par=get(path==='/'?'/':parentOf(path).dir);ent.push(['.',n,path],['..',par,parentOf(path).dir]);}
  sortE(ent);
  if(!can(n,1)&&L){ent.forEach(e=>{o.out('?????????? ? ? ? ?            ? '+e[0]);});return;}
  fmt(ent,true);
  if(R)ent.filter(e=>e[1].t==='d'&&e[0]!=='.'&&e[0]!=='..').forEach(e=>{o.out('');showDir((name==='.'?'.':name.replace(/\/$/,''))+'/'+e[0],e[1],e[2],true);});
 };
 dirs.forEach(([x,n,p],i)=>{if(files.length||i)o.out('');showDir(x,n,p,files.length||dirs.length>1||R);});
 return code;
});
function hashN(s){let h=0;for(const c of s)h=(h*31+c.charCodeAt(0))%800000;return h;}
function suffix(n){if(n.t==='d')return '/';if(n.t==='l')return '@';if(n.t==='p')return '|';if(n.m&0o111)return '*';return '';}
def('dir',(a,o,io,ctx)=>CMDS.ls(a,o,Object.assign({},io,{stdoutTTY:false}),ctx));

def('mkdir',(a,o)=>{
 const {f,a:t}=parseOpts(a,'m:');let code=0;
 if(!t.length){o.err("mkdir: opérande manquant\nSaisissez « mkdir --help » pour plus d'informations.");return 1;}
 let mode=0o777&~cur().umask;
 if(f.m){if(/^[0-7]+$/.test(f.m))mode=parseInt(f.m,8);else{try{mode=symMode(f.m,0o777&~cur().umask,true);}catch(e){o.err(`mkdir: mode incorrect « ${f.m} »`);return 1;}}}
 for(const name of t){
  const p=norm(name);
  if(f.p){let path='';for(const s of p.split('/').filter(Boolean)){const par=get(path||'/');path+='/'+s;const ex=get(path);
    if(ex){if(ex.t!=='d'){o.err(`mkdir: impossible de créer le répertoire « ${name} »: Le fichier existe`);code=1;break;}continue;}
    if(!can(par,2)||!can(par,1)){o.err(`mkdir: impossible de créer le répertoire « ${name} »: Permission non accordée`);code=1;break;}
    par.ch[s]=D(path===p?mode:(0o777&~cur().umask)|0o300,me(),primaryGroup(par));par.ch[s].mt=Date.now();if(par.m&0o2000)par.ch[s].m|=0o2000;
    if(f.v)o.out(`mkdir: création du répertoire '${path.replace(norm('.')+'/','')}'`);}
   continue;}
  const pr=parentOf(p);const par=get(pr.dir);
  if(!par){o.err(`mkdir: impossible de créer le répertoire « ${name} »: Aucun fichier ou dossier de ce type`);code=1;continue;}
  if(par.ch[pr.name]){o.err(`mkdir: impossible de créer le répertoire « ${name} »: Le fichier existe`);code=1;continue;}
  if(!can(par,2)||!can(par,1)){o.err(`mkdir: impossible de créer le répertoire « ${name} »: Permission non accordée`);code=1;continue;}
  par.ch[pr.name]=D(mode,me(),primaryGroup(par));par.ch[pr.name].mt=Date.now();if(par.m&0o2000)par.ch[pr.name].m|=0o2000;
  if(f.v)o.out(`mkdir: création du répertoire '${name}'`);
 }
 return code;
});
def('rmdir',(a,o)=>{
 const {f,a:t}=parseOpts(a,'');let code=0;
 if(!t.length){o.err('rmdir: opérande manquant');return 1;}
 for(const name of t){
  let paths=[norm(name)];
  if(f.p){let p=norm(name);while(true){p=parentOf(p).dir;if(p==='/'||!name.includes('/'))break;if(norm(p)===norm('.'))break;paths.push(p);if(!name.slice(0,name.lastIndexOf('/')).includes('/')&&p===norm(name.split('/')[0]))break;}
   paths=[];let parts=name.replace(/\/+$/,'').split('/');while(parts.length){paths.push(norm(parts.join('/')));parts.pop();}}
  for(const p of paths){
   const n=get(p,true);const pr=parentOf(p);const par=get(pr.dir);
   if(!n){o.err(`rmdir: impossible de supprimer '${name}': Aucun fichier ou dossier de ce type`);code=1;break;}
   if(n.t!=='d'){o.err(`rmdir: impossible de supprimer '${name}': N'est pas un dossier`);code=1;break;}
   if(Object.keys(n.ch).length){o.err(`rmdir: impossible de supprimer '${p===norm(name)?name:p}': Le dossier n'est pas vide`);code=1;break;}
   if(!can(par,2)||!can(par,1)){o.err(`rmdir: impossible de supprimer '${name}': Permission non accordée`);code=1;break;}
   delete par.ch[pr.name];if(f.v)o.out(`rmdir: suppression du répertoire, '${p}'`);
  }
 }
 return code;
});
def('touch',(a,o)=>{const {a:t}=parseOpts(a,'d:t:r:');let code=0;
 if(!t.length){o.err("touch: opérande de fichier manquant");return 1;}
 t.forEach(name=>{const n=get(name);if(n){if(!can(n,2)&&n.u!==me()){o.err(`touch: impossible de faire un touch '${name}': Permission non accordée`);code=1;return;}n.mt=Date.now();return;}
  const pr=parentOf(norm(name));const par=get(pr.dir);
  if(!par||par.t!=='d'){o.err(`touch: impossible de faire un touch '${name}': Aucun fichier ou dossier de ce type`);code=1;return;}
  if(!can(par,2)||!can(par,1)){o.err(`touch: impossible de faire un touch '${name}': Permission non accordée`);code=1;return;}
  par.ch[pr.name]=F(0o666&~cur().umask,me(),primaryGroup(par),'');par.ch[pr.name].mt=Date.now();});return code;});

function canDelete(par,n){
 if(!can(par,2)||!can(par,1))return false;
 if((par.m&0o1000)&&!isRoot()&&n.u!==me()&&par.u!==me())return false;return true;}
def('rm',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'');let code=0;const rec=f.r||f.R||f['--recursive'];
 const inter=f.i&&!(f.f&&a.join(' ').lastIndexOf('f')>a.join(' ').lastIndexOf('i'));
 if(!t.length){o.err("rm: opérande manquant");return 1;}
 const del=(name,p)=>{
  const n=get(p,true);const pr=parentOf(p);const par=get(pr.dir);
  if(!n){if(!f.f){o.err(`rm: impossible de supprimer '${name}': Aucun fichier ou dossier de ce type`);code=1;}return;}
  if(n.t==='d'&&!rec){o.err(`rm: impossible de supprimer '${name}': est un dossier`);code=1;return;}
  if(n.t==='d'){
   if(inter){const r=ask(ctx,`rm : descendre dans le répertoire '${name}' ? `);if(!/^[oOyY]/.test(r))return;}
   if(!can(n,4)||!can(n,1)){o.err(`rm: impossible de supprimer '${name}': Permission non accordée`);code=1;return;}
   Object.keys(n.ch).forEach(k=>del(name.replace(/\/$/,'')+'/'+k,(p==='/'?'':p)+'/'+k));
   if(Object.keys(n.ch).length)return;
  }
  if(inter){const r=ask(ctx,`rm : supprimer ${n.t==='d'?'le répertoire':n.c===''?'fichier vide':'fichier'} '${name}' ? `);if(!/^[oOyY]/.test(r))return;}
  else if(n.t==='f'&&!can(n,2)&&!f.f&&n.u===me()&&io.stdinTTY){const r=ask(ctx,`rm : supprimer fichier protégé en écriture '${name}' ? `);if(!/^[oOyY]/.test(r))return;}
  if(!canDelete(par,n)){o.err(`rm: impossible de supprimer '${name}': Permission non accordée`);code=1;return;}
  delete par.ch[pr.name];if(f.v)o.out(`'${name}' supprimé`);
 };
 t.forEach(name=>{if(norm(name)==='/'){o.err("rm: il est dangereux d'opérer récursivement sur '/'\nrm: utilisez --no-preserve-root pour inhiber cette mesure de sécurité");code=1;return;}del(name,norm(name));});
 return code;
});
def('cp',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'');const rec=f.r||f.R||f.a;let code=0;
 if(t.length<2){o.err(t.length?`cp: opérande de fichier cible manquant après '${t[0]}'`:'cp: opérande de fichier manquant');return 1;}
 const dst=t.pop();const dn=get(dst);
 if(t.length>1&&(!dn||dn.t!=='d')){o.err(`cp: la cible '${dst}' n'est pas un répertoire`);return 1;}
 const copy=(src,sp,dp,dname)=>{
  if(src.t==='d'){
   if(!rec){o.err(`cp: -r non spécifié ; omission du répertoire '${sp}'`);code=1;return;}
   if(!can(src,4)||!can(src,1)){o.err(`cp: impossible d'accéder à '${sp}': Permission non accordée`);code=1;return;}
   let ex=get(dp);
   const pr=parentOf(dp);const par=get(pr.dir);
   if(!ex){if(!can(par,2)){o.err(`cp: impossible de créer le répertoire '${dname}': Permission non accordée`);code=1;return;}
    ex=D(f.p||f.a?src.m:src.m&~cur().umask,f.p||f.a?src.u:me(),f.p||f.a?src.g:primaryGroup(par));ex.mt=Date.now();par.ch[pr.name]=ex;}
   Object.entries(src.ch).forEach(([k,v])=>copy(v,sp+'/'+k,dp+'/'+k,dname+'/'+k));return;}
  if(!can(src,4)){o.err(`cp: impossible d'ouvrir '${sp}' en lecture: Permission non accordée`);code=1;return;}
  const ex=get(dp);
  if(ex&&ex.t==='d'){o.err(`cp: impossible d'écraser le répertoire '${dname}' par un non-répertoire`);code=1;return;}
  if(ex){
   if(f.i){const r=ask(ctx,`cp : écraser '${dname}' ? `);if(!/^[oOyY]/.test(r))return;}
   if(!can(ex,2)){
    if(f.f){const pr=parentOf(dp);const par=get(pr.dir);if(canDelete(par,ex)){delete par.ch[pr.name];}else{o.err(`cp: impossible de créer le fichier standard '${dname}': Permission non accordée`);code=1;return;}}
    else{o.err(`cp: impossible de créer le fichier standard '${dname}': Permission non accordée`);code=1;return;}}
   else{ex.c=content(src,norm(sp));ex.mt=Date.now();if(f.p||f.a){ex.m=src.m;ex.u=src.u;ex.g=src.g;}if(f.v)o.out(`'${sp}' -> '${dname}'`);return;}
  }
  const pr=parentOf(dp);const par=get(pr.dir);
  if(!par||par.t!=='d'){o.err(`cp: impossible de créer le fichier standard '${dname}': Aucun fichier ou dossier de ce type`);code=1;return;}
  if(!can(par,2)||!can(par,1)){o.err(`cp: impossible de créer le fichier standard '${dname}': Permission non accordée`);code=1;return;}
  const keep=f.p||f.a;
  const nn=F(keep?src.m:(src.m&0o7777&~cur().umask),keep&&isRoot()?src.u:me(),keep&&isRoot()?src.g:primaryGroup(par),content(src,norm(sp)));
  if(src.bin)nn.bin=src.bin;nn.mt=keep?src.mt:Date.now();par.ch[pr.name]=nn;if(f.v)o.out(`'${sp}' -> '${dname}'`);
 };
 for(const s of t){
  const r=lookup(s);if(r&&r.denied){o.err(`cp: impossible d'évaluer '${s}': Permission non accordée`);code=1;continue;}
  const sn=r&&r.n;if(!sn){o.err(`cp: impossible d'évaluer '${s}': Aucun fichier ou dossier de ce type`);code=1;continue;}
  const base=norm(s).split('/').pop();
  const target=(dn&&dn.t==='d')?norm(dst)+'/'+base:norm(dst);
  const shown=(dn&&dn.t==='d')?dst.replace(/\/$/,'')+'/'+base:dst;
  copy(sn,s,target,shown);
 }
 return code;
});
def('mv',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'');let code=0;
 if(t.length<2){o.err(t.length?`mv: opérande de fichier cible manquant après '${t[0]}'`:'mv: opérande de fichier manquant');return 1;}
 const dst=t.pop();const dn=get(dst);
 if(t.length>1&&(!dn||dn.t!=='d')){o.err(`mv: la cible '${dst}' n'est pas un répertoire`);return 1;}
 for(const s of t){
  const sp=norm(s);const sn=get(sp,true);const spr=parentOf(sp);const spar=get(spr.dir);
  if(!sn){o.err(`mv: impossible d'évaluer '${s}': Aucun fichier ou dossier de ce type`);code=1;continue;}
  const target=(dn&&dn.t==='d')?norm(dst)+'/'+spr.name:norm(dst);
  if(target===sp)continue;
  if((target+'/').startsWith(sp+'/')){o.err(`mv: impossible de déplacer '${s}' vers un sous-répertoire de lui-même, '${dst}'`);code=1;continue;}
  const tpr=parentOf(target);const tpar=get(tpr.dir);
  if(!tpar){o.err(`mv: impossible de déplacer '${s}' vers '${dst}': Aucun fichier ou dossier de ce type`);code=1;continue;}
  if(!canDelete(spar,sn)||!can(tpar,2)||!can(tpar,1)){o.err(`mv: impossible de déplacer '${s}' vers '${dst}': Permission non accordée`);code=1;continue;}
  const ex=tpar.ch[tpr.name];
  if(ex){
   if(ex.t==='d'&&sn.t!=='d'){o.err(`mv: impossible d'écraser le répertoire '${dst}' par un non-répertoire`);code=1;continue;}
   if(ex.t==='d'&&Object.keys(ex.ch).length){o.err(`mv: impossible de déplacer '${s}' vers '${dst}': Le dossier n'est pas vide`);code=1;continue;}
   if(f.i&&!f.f){const r=ask(ctx,`mv : remplacer '${tpr.name}' ? `);if(!/^[oOyY]/.test(r))continue;}
  }
  delete spar.ch[spr.name];tpar.ch[tpr.name]=sn;if(f.v)o.out(`renommé '${s}' -> '${dst}'`);
 }
 return code;
});
def('ln',(a,o)=>{const {f,a:t}=parseOpts(a,'');if(t.length<1){o.err('ln: opérande de fichier manquant');return 1;}
 const src=t[0];let dst=t[1]||src.split('/').pop();const dn=get(dst);if(dn&&dn.t==='d')dst=dst+'/'+src.split('/').pop();
 const pr=parentOf(norm(dst));const par=get(pr.dir);
 if(par.ch[pr.name]&&!f.f){o.err(`ln: impossible de créer le lien ${f.s?'symbolique ':''}'${dst}': Le fichier existe`);return 1;}
 if(!can(par,2)){o.err(`ln: impossible de créer le lien '${dst}': Permission non accordée`);return 1;}
 if(f.s){const l=L(src);l.u=me();l.g=primaryGroup(par);l.mt=Date.now();par.ch[pr.name]=l;return 0;}
 const sn=get(src);if(!sn){o.err(`ln: impossible d'accéder à '${src}': Aucun fichier ou dossier de ce type`);return 1;}
 if(sn.t==='d'){o.err(`ln: ${src}: liens physiques non permis pour un répertoire`);return 1;}
 par.ch[pr.name]=sn;return 0;});

/* ---------- droits ---------- */
function symMode(spec,curm,isDir){
 let m=curm;
 for(const part of spec.split(',')){
  const mm=part.match(/^([ugoa]*)((?:[+\-=][rwxXst]*)+)$/);if(!mm)throw 'bad';
  const who=mm[1]||'a';const noWho=!mm[1];
  const ops=mm[2].match(/[+\-=][rwxXst]*/g);
  for(const op of ops){
   const o=op[0],perms=op.slice(1);
   let bits=0;const hasX=perms.includes('x')||(perms.includes('X')&&(isDir||(m&0o111)));
   const cats=[];if(who.includes('u')||who.includes('a'))cats.push(6);if(who.includes('g')||who.includes('a'))cats.push(3);if(who.includes('o')||who.includes('a'))cats.push(0);
   for(const sh of cats){
    let b=(perms.includes('r')?4:0)|(perms.includes('w')?2:0)|(hasX?1:0);
    let mask=noWho?(~cur().umask)&0o777:0o777;
    const v=(b<<sh)&mask;
    if(o==='+')m|=v;else if(o==='-')m&=~v;else m=(m&~(7<<sh))|v;
   }
   let sp=0;if(perms.includes('s')){if(who.includes('u')||who.includes('a'))sp|=0o4000;if(who.includes('g')||who.includes('a'))sp|=0o2000;}
   if(perms.includes('t'))sp|=0o1000;
   if(o==='+')m|=sp;else if(o==='-')m&=~sp;else if(o==='='){if(who.includes('u')||who.includes('a'))m&=~0o4000;if(who.includes('g')||who.includes('a'))m&=~0o2000;m|=sp;}
  }
 }
 return m;
}
def('chmod',(a,o)=>{
 const t=[];let R=false,v=false,spec=null;
 for(const x of a){if(spec===null&&/^-[Rvcf]+$/.test(x)){if(x.includes('R'))R=true;if(x.includes('v'))v=true;continue;}if(spec===null){spec=x;continue;}t.push(x);}
 if(!spec||!t.length){o.err(spec?`chmod: opérande manquant après « ${spec} »`:'chmod: opérande manquant');return 1;}
 let code=0;
 const apply=(name,n,p)=>{
  if(n.u!==me()&&!isRoot()){o.err(`chmod: modification des permissions de '${name}': Opération non permise`);code=1;return;}
  const old=n.m;
  if(/^[0-7]{1,4}$/.test(spec)){let val=parseInt(spec,8);if(spec.length<=3&&n.t==='d')val|=(n.m&0o6000);n.m=val;}
  else{try{n.m=symMode(spec,n.m,n.t==='d');}catch(e){o.err(`chmod: mode incorrect : « ${spec} »`);code=1;throw 'stop';}}
  if(v)o.out(`le mode de '${name}' a été modifié de ${old.toString(8).padStart(4,'0')} (${permStr({t:n.t,m:old}).slice(1)}) en ${n.m.toString(8).padStart(4,'0')} (${permStr(n).slice(1)})`);
  if(R&&n.t==='d')Object.entries(n.ch).forEach(([k,c])=>{if(c.t!=='l')apply(name+'/'+k,c,p+'/'+k);});
 };
 try{for(const name of t){const r=lookup(name);if(r&&r.denied){o.err(`chmod: impossible d'accéder à '${name}': Permission non accordée`);code=1;continue;}
  if(!r||!r.n){o.err(`chmod: impossible d'accéder à '${name}': Aucun fichier ou dossier de ce type`);code=1;continue;}apply(name,r.n,r.path);}}catch(e){if(e!=='stop')throw e;}
 return code;
});
def('chown chgrp',null);
CMDS.chown=(a,o)=>{const {f,a:t}=parseOpts(a,'');if(t.length<2){o.err('chown: opérande manquant');return 1;}
 const spec=t.shift();let [u,g]=spec.includes(':')?spec.split(':'):[spec,undefined];
 if(spec.endsWith(':')&&u)g=nameOfGid(S.users[u]?S.users[u].gid:-1);
 if(u&&!S.users[u]){o.err(`chown: utilisateur incorrect: « ${spec} »`);return 1;}
 if(g&&!S.groups[g]){o.err(`chown: groupe incorrect: « ${spec} »`);return 1;}
 let code=0;const apply=(name,n)=>{
  if(!isRoot()&&(u&&u!==n.u||n.u!==me()||(g&&!effGroups().includes(g)))){o.err(`chown: modification du propriétaire de '${name}': Opération non permise`);code=1;return;}
  if(u)n.u=u;if(g)n.g=g;if(f.v)o.out(`le propriétaire de '${name}' a été modifié`);if(f.R&&n.t==='d')Object.entries(n.ch).forEach(([k,c])=>apply(name+'/'+k,c));};
 t.forEach(name=>{const n=get(name);if(!n){o.err(`chown: impossible d'accéder à '${name}': Aucun fichier ou dossier de ce type`);code=1;return;}apply(name,n);});return code;};
CMDS.chgrp=(a,o,io,ctx)=>{const {f,a:t}=parseOpts(a,'');if(t.length<2){o.err('chgrp: opérande manquant');return 1;}
 const g=t.shift();if(!S.groups[g]){o.err(`chgrp: groupe incorrect: « ${g} »`);return 1;}
 let code=0;const apply=(name,n)=>{if(!isRoot()&&(n.u!==me()||!effGroups().includes(g))){if(!f.f)o.err(`chgrp: modification du groupe de '${name}': Opération non permise`);code=1;return;}n.g=g;if(f.v)o.out(`le groupe de '${name}' a été modifié en ${g}`);if(f.R&&n.t==='d')Object.entries(n.ch).forEach(([k,c])=>apply(name+'/'+k,c));};
 t.forEach(name=>{const n=get(name);if(!n){o.err(`chgrp: impossible d'accéder à '${name}': Aucun fichier ou dossier de ce type`);code=1;return;}apply(name,n);});return code;};
def('umask',(a,o)=>{
 if(!a.length){o.out(cur().umask.toString(8).padStart(4,'0'));return 0;}
 if(a[0]==='-S'){const m=~cur().umask&0o777;const t=v=>((v&4)?'r':'')+((v&2)?'w':'')+((v&1)?'x':'');o.out(`u=${t(m>>6&7)},g=${t(m>>3&7)},o=${t(m&7)}`);return 0;}
 if(a[0]==='-p'){o.out('umask '+cur().umask.toString(8).padStart(4,'0'));return 0;}
 if(a[0]==='--help'){o.out(HELP.umask);return 0;}
 if(/^[0-7]{1,4}$/.test(a[0])){cur().umask=parseInt(a[0],8)&0o777;return 0;}
 try{const m=symMode(a[0],~cur().umask&0o777,true);cur().umask=~m&0o777;return 0;}catch(e){}
 o.err(`-bash: umask: ${a[0]} : chiffre octal hors plage`);return 1;
});

/* ---------- lecture / filtres ---------- */
function readInputs(files,o,io,ctx,cmdname){
 // renvoie liste [{name,text}] ; stdin si vide
 if(!files.length||(files.length===1&&files[0]==='-'))return [{name:'-',text:needStdin(io,ctx)}];
 const out=[];
 for(const name of files){
  if(name==='-'){out.push({name,text:needStdin(io,ctx)});continue;}
  const r=lookup(name);
  if(r&&r.denied){o.err(`${cmdname}: ${name}: Permission non accordée`);out.push(null);continue;}
  if(!r||!r.n){o.err(`${cmdname}: ${name}: Aucun fichier ou dossier de ce type`);out.push(null);continue;}
  if(r.n.t==='d'){o.err(`${cmdname}: ${name}: est un dossier`);out.push(null);continue;}
  if(!can(r.n,4)){o.err(`${cmdname}: ${name}: Permission non accordée`);out.push(null);continue;}
  out.push({name,text:readNode(r.n,r.path)});
 }
 return out;
}
const lines=t=>{if(!t)return [];const l=t.split('\n');if(l[l.length-1]==='')l.pop();return l;};
def('cat',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'');
 const ins=readInputs(t,o,io,ctx,'cat');let n=1,code=0;
 for(const x of ins){if(!x){code=1;continue;}
  let txt=x.text;
  if(f.n||f.b||f.A||f.E||f.T||f.v||f.s){
   let ls=lines(txt);if(f.s)ls=ls.filter((l,i)=>!(l===''&&ls[i-1]===''));
   txt=ls.map(l=>{if(f.T||f.A)l=l.replace(/\t/g,'^I');if(f.E||f.A)l+='$';if(f.b&&l==='')return l;if(f.n||f.b)return String(n++).padStart(6)+'\t'+l;return l;}).join('\n')+(ls.length?'\n':'');
  }
  o.raw(txt);}
 return code;});
def('tac',(a,o,io,ctx)=>{readInputs(a,o,io,ctx,'tac').forEach(x=>{if(x)o.raw(lines(x.text).reverse().map(l=>l+'\n').join(''));});return 0;});
def('less more most',(a,o,io,ctx)=>{
 const {a:t}=parseOpts(a,'');
 const ins=readInputs(t,o,io,ctx,'less');
 ins.forEach((x,i)=>{if(!x)return;if(ins.length>1)o.out(`::::::::::::::\n${x.name}\n::::::::::::::`);o.raw(x.text);});
 if(io.stdoutTTY)io.events.push({fd:1,s:'(END) — pagination simulée : dans un vrai terminal, Espace = page suivante, b = page précédente, :n = fichier suivant, /mot = chercher, q = quitter\n',cls:'hint'});
 return ins.some(x=>!x)?1:0;});
function numOpt(a,def){ // gère -n N, -N, -n +N, -n -N, -c
 let n=def,mode='n',plus=false,neg=false,files=[],q=false,v=false;
 for(let i=0;i<a.length;i++){const x=a[i];
  if(/^-\d+$/.test(x)){n=+x.slice(1);continue;}
  if(x==='-n'||x==='-c'||x==='--lines'||x==='--bytes'){mode=x.includes('c')||x.includes('bytes')?'c':'n';let v2=a[++i]||'';if(v2.startsWith('+'))plus=true;if(v2.startsWith('-'))neg=true;n=Math.abs(parseInt(v2));continue;}
  const m=x.match(/^-([nc])([+-]?\d+)$/);if(m){mode=m[1];if(m[2].startsWith('+'))plus=true;if(m[2].startsWith('-'))neg=true;n=Math.abs(+m[2]);continue;}
  if(x==='-q')q=true;else if(x==='-v')v=true;else files.push(x);}
 return {n,mode,plus,neg,files,q,v};
}
def('head',(a,o,io,ctx)=>{const p=numOpt(a,10);if(isNaN(p.n)){o.err('head: nombre de lignes incorrect');return 1;}const ins=readInputs(p.files,o,io,ctx,'head');
 ins.forEach((x,i)=>{if(!x)return;if((ins.length>1&&!p.q)||p.v)o.raw((i?'\n':'')+`==> ${x.name} <==\n`);
  if(p.mode==='c'){o.raw(p.neg?x.text.slice(0,-p.n):x.text.slice(0,p.n));return;}
  const l=lines(x.text);const r=p.neg?l.slice(0,Math.max(0,l.length-p.n)):l.slice(0,p.n);o.raw(r.map(s=>s+'\n').join(''));});return ins.some(x=>!x)?1:0;});
def('tail',(a,o,io,ctx)=>{const p=numOpt(a.filter(x=>x!=='-f'),10);const ins=readInputs(p.files,o,io,ctx,'tail');
 ins.forEach((x,i)=>{if(!x)return;if((ins.length>1&&!p.q)||p.v)o.raw((i?'\n':'')+`==> ${x.name} <==\n`);
  if(p.mode==='c'){o.raw(p.plus?x.text.slice(p.n-1):x.text.slice(-p.n));return;}
  const l=lines(x.text);const r=p.plus?l.slice(Math.max(0,p.n-1)):(p.n?l.slice(-p.n):[]);o.raw(r.map(s=>s+'\n').join(''));});return ins.some(x=>!x)?1:0;});
def('wc',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'');let sel=['l','w','c','m','L'].filter(k=>f[k]);if(!sel.length)sel=['l','w','c'];
 const order=['l','w','m','c','L'];sel=order.filter(k=>sel.includes(k));
 const ins=readInputs(t,o,io,ctx,'wc');const tot={l:0,w:0,c:0,m:0,L:0};const rows=[];
 ins.forEach(x=>{if(!x)return;const s=x.text;const v={l:(s.match(/\n/g)||[]).length,w:(s.match(/[^ \t\n\r\v\f]+/g)||[]).length,c:new TextEncoder().encode(s).length,m:[...s].length,L:Math.max(0,...lines(s).map(l=>[...l.replace(/\t/g,'        ')].length))};
  for(const k in tot)tot[k]=k==='L'?Math.max(tot[k],v[k]):tot[k]+v[k];rows.push([v,x.name]);});
 if(rows.length>1)rows.push([tot,'total']);
 const W=sel.length===1&&rows.length===1?0:Math.max(1,...rows.map(r=>Math.max(...sel.map(k=>String(r[0][k]).length))));
 rows.forEach(([v,nm])=>o.out(sel.map(k=>String(v[k]).padStart(W)).join(' ')+(nm==='-'?'':' '+nm)));
 return ins.some(x=>!x)?1:0;});
function parseList(s){const r=[];for(const p of s.split(',')){const m=p.match(/^(\d*)-(\d*)$/);if(m)r.push([m[1]?+m[1]:1,m[2]?+m[2]:Infinity]);else r.push([+p,+p]);}return r;}
const inList=(i,l)=>l.some(([a,b])=>i>=a&&i<=b);
def('cut',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'d:f:c:b:');
 if(!f.f&&!f.c&&!f.b){o.err("cut: vous devez spécifier une liste d'octets, de caractères ou de champs\nSaisissez « cut --help » pour plus d'informations.");return 1;}
 const d=f.d===undefined?'\t':f.d;if(d.length>1){o.err('cut: le délimiteur doit être un caractère unique');return 1;}
 const out=f['--output-delimiter']!==undefined?f['--output-delimiter']:d;
 const ins=readInputs(t,o,io,ctx,'cut');
 ins.forEach(x=>{if(!x)return;lines(x.text).forEach(l=>{
  if(f.c||f.b){const L=parseList(f.c||f.b);o.out([...l].filter((c,i)=>inList(i+1,L)).join(''));return;}
  const L=parseList(f.f);if(!l.includes(d)){if(!f.s)o.out(l);return;}
  o.out(l.split(d).filter((c,i)=>inList(i+1,L)).join(out));});});return 0;});
function trSet(s){
 s=s.replace(/\[:(\w+):\]/g,(m,c)=>({upper:'A-Z',lower:'a-z',digit:'0-9',space:' \t\n\r\v\f',blank:' \t',alpha:'a-zA-Z',alnum:'a-zA-Z0-9',punct:'!-/:-@[-`{-~'}[c]||m));
 s=s.replace(/\\(n|t|r|\\)/g,(m,c)=>({n:'\n',t:'\t',r:'\r','\\':'\\'}[c]));
 const r=[];const ch=[...s];for(let i=0;i<ch.length;i++){if(ch[i+1]==='-'&&ch[i+2]!==undefined){for(let c=ch[i].charCodeAt(0);c<=ch[i+2].charCodeAt(0);c++)r.push(String.fromCharCode(c));i+=2;}else r.push(ch[i]);}return r;}
def('tr',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'');
 if(!t.length){o.err("tr: opérande manquant\nSaisissez « tr --help » pour plus d'informations.");return 1;}
 if(io.stdinTTY&&ctx.ttyIn==null&&false){}
 let txt=needStdin(io,ctx);let s1=trSet(t[0]);const s2=t[1]!==undefined?trSet(t[1]):null;
 if(f.c){const set=new Set(s1);txt=[...txt].map(c=>set.has(c)?c:'\u0002'+c).join('');s1=null;}
 let res='';
 if(f.d){const set=new Set(s1||[]);res=[...txt].filter(c=>f.c?!c.startsWith('\u0002')&&false:!set.has(c)).join('');if(f.c){res=[...txt.replace(/\u0002./g,'')].join('');}}
 else if(s2&&s1){const map={};s1.forEach((c,i)=>map[c]=s2[Math.min(i,s2.length-1)]);res=[...txt].map(c=>map[c]!==undefined?map[c]:c).join('');}
 else if(s2&&f.c){res=txt.replace(/\u0002./g,s2[s2.length-1]);}
 else res=txt.replace(/\u0002/g,'');
 if(f.s){const sq=new Set(s2||s1||[]);let r2='';for(const c of res){if(sq.has(c)&&r2.endsWith(c))continue;r2+=c;}res=r2;}
 o.raw(res);return 0;});
def('sort',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'t:k:o:');
 const ins=readInputs(t,o,io,ctx,'sort');let all=[];ins.forEach(x=>{if(x)all.push(...lines(x.text));});
 const key=l=>{if(!f.k)return l;const [s,e]=String(f.k).split(',').map(x=>parseInt(x));const parts=f.t!==undefined?l.split(f.t):l.trim().split(/\s+/);return parts.slice(s-1,e?e:parts.length).join(f.t||' ');};
 const cmp=(x,y)=>{let A=key(x),Bv=key(y);if(f.f){A=A.toLowerCase();Bv=Bv.toLowerCase();}
  if(f.n||f.h){const d=(parseFloat(A)||0)-(parseFloat(Bv)||0);if(d)return d;}
  return collate(A,Bv);};
 all.sort(cmp);if(f.r)all.reverse();if(f.u)all=all.filter((l,i)=>i===0||cmp(l,all[i-1])!==0);
 const res=all.map(l=>l+'\n').join('');
 if(f.o){const fh=openOut(f.o,false,[]);if(fh&&fh.n)fh.n.c=res;return 0;}
 o.raw(res);return 0;});
def('uniq',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'');const ins=readInputs(t.slice(0,1),o,io,ctx,'uniq');const l=ins[0]?lines(ins[0].text):[];
 const grp=[];l.forEach(x=>{const k=f.i?x.toLowerCase():x;if(grp.length&&grp[grp.length-1].k===k)grp[grp.length-1].n++;else grp.push({k,l:x,n:1});});
 const res=grp.filter(g=>f.d?g.n>1:f.u?g.n===1:true).map(g=>(f.c?String(g.n).padStart(7)+' ':'')+g.l+'\n').join('');
 if(t[1]){const fh=openOut(t[1],false,[]);if(fh&&fh.n)fh.n.c=res;}else o.raw(res);return 0;});
def('grep egrep fgrep',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'e:m:');
 let pat=f.e!==undefined?f.e:t.shift();
 if(pat===undefined){o.err("Utilisation : grep [OPTION]... MOTIFS [FICHIER]...\nExécutez « grep --help » pour obtenir des renseignements complémentaires.");return 2;}
 let src=pat;
 if(f.F)src=src.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 else if(!f.E){src=src.replace(/\\([(){}|+?])/g,'\u0001$1').replace(/([(){}|+?])/g,'\\$1').replace(/\u0001([(){}|+?])/g,'$1');}
 if(f.w)src='\\b(?:'+src+')\\b';if(f.x)src='^(?:'+src+')$';
 let re;try{re=new RegExp(src,f.i?'i':'');}catch(e){o.err('grep: expression rationnelle incorrecte');return 2;}
 let files=t;
 if(f.r||f.R){const acc=[];const walk=(p,shown)=>{const n=get(p);if(!n)return;if(n.t==='d'){if(!can(n,4)||!can(n,1)){o.err(`grep: ${shown}: Permission non accordée`);return;}Object.keys(n.ch).sort().forEach(k=>walk(p+'/'+k,shown.replace(/\/$/,'')+'/'+k));}else if(n.t==='f')acc.push(shown);};(files.length?files:['.']).forEach(x=>walk(norm(x),x));files=acc;}
 const ins=readInputs(files,o,io,ctx,'grep');let found=false;const multi=files.length>1&&!f.h;
 ins.forEach(x=>{if(!x)return;let c=0;
  lines(x.text).forEach((l,i)=>{const m=re.test(l);if(m!==!!f.v){c++;found=true;if(f.c||f.l||f.q||f.L)return;if(f.m&&c>+f.m)return;
   if(f.o&&!f.v){const g=new RegExp(re.source,'g'+(f.i?'i':''));(l.match(g)||[]).forEach(mm=>o.out((multi?x.name+':':'')+(f.n?(i+1)+':':'')+mm));return;}
   const pre=(multi?x.name+':':'')+(f.n?(i+1)+':':'');
   if(io.stdoutTTY&&!f.v){io.events.push({fd:1,s:pre,cls:'gp'});const g=new RegExp(re.source,'g'+(f.i?'i':''));let last=0;let mm;while((mm=g.exec(l))&&mm[0]!==''){io.events.push({fd:1,s:l.slice(last,mm.index)});io.events.push({fd:1,s:mm[0],cls:'gm'});last=mm.index+mm[0].length;}io.events.push({fd:1,s:l.slice(last)+'\n'});}
   else o.out(pre+l);}});
  if(f.c)o.out((multi?x.name+':':'')+c);if(f.l&&c)o.out(x.name);if(f.L&&!c)o.out(x.name);});
 return ins.some(x=>!x)&&!f.s?2:(found?0:1);});
def('nl',(a,o,io,ctx)=>{const {a:t}=parseOpts(a,'b:');let n=1;readInputs(t,o,io,ctx,'nl').forEach(x=>{if(!x)return;lines(x.text).forEach(l=>o.out(l.trim()?String(n++).padStart(6)+'\t'+l:''));});return 0;});
def('rev',(a,o,io,ctx)=>{readInputs(a,o,io,ctx,'rev').forEach(x=>{if(x)lines(x.text).forEach(l=>o.out([...l].reverse().join('')));});return 0;});
def('tee',(a,o,io,ctx)=>{const {f,a:t}=parseOpts(a,'');const txt=needStdin(io,ctx);t.forEach(name=>{const errs=[];const fh=openOut(name,!!f.a,errs);errs.forEach(e=>o.err(e.replace('-bash','tee')));if(fh&&fh.n)fh.n.c+=txt;else if(fh&&fh.dev==='tty')o.raw(txt);});o.raw(txt);return 0;});
def('seq',(a,o)=>{const {f,a:t}=parseOpts(a,'s:');let [x,y,z]=t.map(Number);if(t.length===1){y=x;x=1;z=1;}else if(t.length===2){z=1;}else{[x,z,y]=[x,y,z];}
 if(t.length===0){o.err('seq: opérande manquant');return 1;}const r=[];for(let i=x;z>0?i<=y:i>=y;i+=z){r.push(i);if(r.length>10000)break;}o.raw(r.join(f.s!==undefined?f.s:'\n')+'\n');return 0;});
def('sed',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'e:');let script=f.e!==undefined?f.e:t.shift();if(!script){o.err('Utilisation : sed [OPTION]... {script} [fichier-d-entrée]...');return 1;}
 const ins=readInputs(t,o,io,ctx,'sed');let all=[];ins.forEach(x=>{if(x)all.push(...lines(x.text));});
 const cmds=script.split(';').map(s=>s.trim()).filter(Boolean);const res=[];
 all.forEach((l,i)=>{let del=false,printed=[];
  for(const c of cmds){
   let m;let addr=null,cmdx=c;
   if((m=c.match(/^(\d+|\$)(?:,(\d+|\$))?(.*)$/))){const s=m[1]==='$'?all.length:+m[1],e=m[2]?(m[2]==='$'?all.length:+m[2]):s;if(i+1<s||i+1>e)continue;cmdx=m[3];}
   else if((m=c.match(/^\/(.*?)\/(.*)$/))&&!c.startsWith('s')){if(!new RegExp(m[1]).test(l))continue;cmdx=m[2];}
   if(cmdx==='d'){del=true;break;}
   if(cmdx==='p'){printed.push(l);continue;}
   if(cmdx==='q'){res.push(l);return;}
   if((m=cmdx.match(/^s(.)(.*?)\1(.*?)\1([gip0-9]*)$/))){let src=m[2];if(!f.E&&!f.r)src=src.replace(/\\([(){}|+?])/g,'\u0001$1').replace(/([(){}|+?])/g,'\\$1').replace(/\u0001([(){}|+?])/g,'$1');
    const re=new RegExp(src,(m[4].includes('g')?'g':'')+(m[4].includes('i')?'i':''));const nl=l.replace(re,m[3].replace(/\\(\d)/g,'$$$1').replace(/&/g,'$$&'));if(m[4].includes('p')&&nl!==l)printed.push(nl);l=nl;}
  }
  printed.forEach(p=>res.push(p));if(!del&&!f.n)res.push(l);});
 if(f.i){const n=get(t[0]);if(n)n.c=res.map(x=>x+'\n').join('');return 0;}
 o.raw(res.map(x=>x+'\n').join(''));return 0;});
def('awk',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'F:');const prog=t.shift()||'';const fs=f.F;
 const ins=readInputs(t,o,io,ctx,'awk');let NR=0;
 const m=prog.match(/^\s*(?:\/(.*?)\/\s*)?\{\s*print\s*(.*?)\s*\}\s*$/);
 if(!m){o.err("awk: (simulation) seule la forme awk [-F sep] '[/motif/] {print $1, $3}' est gérée");return 2;}
 ins.forEach(x=>{if(!x)return;lines(x.text).forEach(l=>{NR++;if(m[1]&&!new RegExp(m[1]).test(l))return;
  const F2=fs!==undefined?l.split(fs==='\\t'?'\t':fs):l.trim().split(/\s+/);const NF=F2.length;
  const expr=(m[2]||'$0').split(',').map(e=>e.trim().split(/\s+/).map(tok=>{if(tok==='$0')return l;if(tok==='NR')return NR;if(tok==='NF')return NF;if(tok==='$NF')return F2[NF-1];const k=tok.match(/^\$(\d+)$/);if(k)return F2[+k[1]-1]||'';const s=tok.match(/^"(.*)"$/);if(s)return s[1];return tok;}).join(''));
  o.out(expr.join(' '));});});return 0;});
def('paste',(a,o,io,ctx)=>{const {f,a:t}=parseOpts(a,'d:');const ins=readInputs(t,o,io,ctx,'paste').filter(Boolean).map(x=>lines(x.text));const n=Math.max(0,...ins.map(x=>x.length));for(let i=0;i<n;i++)o.out(ins.map(x=>x[i]||'').join(f.d||'\t'));return 0;});
def('diff',(a,o,io,ctx)=>{const ins=readInputs(a.filter(x=>!x.startsWith('-')),o,io,ctx,'diff');if(ins.length<2||!ins[0]||!ins[1])return 2;const A=lines(ins[0].text),Bl=lines(ins[1].text);let d=false;const n=Math.max(A.length,Bl.length);
 for(let i=0;i<n;i++){if(A[i]!==Bl[i]){d=true;if(A[i]!==undefined&&Bl[i]!==undefined){o.out(`${i+1}c${i+1}`);o.out('< '+A[i]);o.out('---');o.out('> '+Bl[i]);}else if(A[i]===undefined){o.out(`${A.length}a${i+1}`);o.out('> '+Bl[i]);}else{o.out(`${i+1}d${Bl.length}`);o.out('< '+A[i]);}}}return d?1:0;});
def('cmp',(a,o,io,ctx)=>{const ins=readInputs(a,o,io,ctx,'cmp');if(!ins[0]||!ins[1])return 2;const x=ins[0].text,y=ins[1].text;for(let i=0;i<Math.max(x.length,y.length);i++)if(x[i]!==y[i]){const ln=(x.slice(0,i).match(/\n/g)||[]).length+1;o.out(`${a[0]} ${a[1]} sont différents : octet ${i+1}, ligne ${ln}`);return 1;}return 0;});
def('md5sum',(a,o,io,ctx)=>{readInputs(a,o,io,ctx,'md5sum').forEach(x=>{if(x)o.out(hash(x.text).replace(/[^a-f0-9]/gi,'').toLowerCase().padEnd(32,'0').slice(0,32)+'  '+x.name);});return 0;});
def('xargs',(a,o,io,ctx)=>{const words=(needStdin(io,ctx).match(/\S+/g)||[]);const cmd=a.length?a:['echo'];return runCmd([...cmd,...words],io,ctx);});
def('yes',(a,o)=>{o.raw(Array(30).fill(a.join(' ')||'y').join('\n')+'\n');o.err('yes: (simulation : arrêté au bout de 30 lignes, sinon Ctrl+C)');return 0;});

/* ---------- infos fichiers / disque ---------- */
def('file',(a,o)=>{a.filter(x=>!x.startsWith('-')).forEach(name=>{const p=norm(name);const r=lookup(p,true);const n=r&&r.n;
 if(!n){o.out(`${name}: cannot open \`${name}' (No such file or directory)`);return;}
 let d;if(n.t==='d')d=(n.m&0o1000?'sticky, ':'')+'directory';else if(n.t==='l')d='symbolic link to '+n.to;else if(n.t==='c')d=`character special (${n.maj}/${n.min})`;else if(n.t==='b')d=`block special (${n.maj}/${n.min})`;
 else if(n.bin)d=(n.m&0o4000?'setuid ':'')+'ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2';
 else{const c=content(n,p);d=!c?'empty':/\.cxx$|\.cpp$/.test(name)?'C++ source, Unicode text, UTF-8 text':c.startsWith('#!')?'POSIX shell script, ASCII text executable':/[^\x00-\x7f]/.test(c)?'Unicode text, UTF-8 text':'ASCII text';}
 o.out(`${name}: ${d}`);});return 0;});
def('stat',(a,o)=>{a.filter(x=>!x.startsWith('-')).forEach(name=>{const p=norm(name);const n=get(p,true);if(!n){o.err(`stat: impossible d'évaluer '${name}': Aucun fichier ou dossier de ce type`);return;}
 const typ={d:'répertoire',f:n.c===''?'fichier vide':'fichier',l:'lien symbolique',c:'fichier spécial de caractères',b:'fichier spécial de blocs'}[n.t];const U=S.users[n.u]||{uid:'?'};const G=S.groups[n.g]||{gid:'?'};const dt=new Date(n.mt).toISOString().replace('T',' ').slice(0,19)+'.000000000 +0100';
 o.out(`  Fichier : ${name}${n.t==='l'?' -> '+n.to:''}\n   Taille : ${size(n,p)}\tBlocs : ${Math.ceil(size(n,p)/4096)*8}\tBlocs d'E/S : 4096   ${typ}\nPériphérique : 8/1\tInœud : ${100000+hashN(p)}   Liens : 1\nAccès : (${n.m.toString(8).padStart(4,'0')}/${permStr(n)})  UID : (${String(U.uid).padStart(5)}/${n.u.padStart(8)})   GID : (${String(G.gid).padStart(5)}/${n.g.padStart(8)})\n Accès : ${dt}\nModif. : ${dt}\nChangt : ${dt}\n  Créé : -`);});return 0;});
function treeSize(n,p){if(n.t!=='d')return Math.max(size(n,p),0);let s=4096;for(const [k,c] of Object.entries(n.ch))if(c.t!=='l')s+=treeSize(c,p+'/'+k);return s;}
function blocks(n,p){if(n.t==='l')return 0;if(n.t!=='d')return Math.ceil(size(n,p)/4096)*4;let s=4;for(const [k,c] of Object.entries(n.ch))s+=blocks(c,p+'/'+k);return s;}
def('du',(a,o)=>{const {f,a:t}=parseOpts(a,'d:');const tg=t.length?t:['.'];let grand=0;
 const show=(v,name)=>{let s;if(f.b)s=String(v.bytes);else if(f.h)s=human(f['--apparent-size']?v.bytes:v.blocks*1024);else if(f.m)s=String(Math.ceil(v.blocks/1024));else s=String(f['--apparent-size']?Math.ceil(v.bytes/1024):v.blocks);o.out(s+'\t'+name);};
 tg.forEach(x=>{const p=norm(x);const n=get(p);if(!n){o.err(`du: impossible d'accéder à '${x}': Aucun fichier ou dossier de ce type`);return;}
  const walk=(n,p,name,depth)=>{if(n.t==='d'&&(!can(n,4)||!can(n,1))&&name!==x){o.err(`du: impossible de lire le répertoire '${name}': Permission non accordée`);return {blocks:4,bytes:4096};}
   let v={blocks:n.t==='d'?4:(n.t==='l'?0:Math.ceil(size(n,p)/4096)*4),bytes:n.t==='l'?0:(n.t==='d'?4096:size(n,p))};
   if(n.t==='d')for(const [k,c] of Object.entries(n.ch)){const r=walk(c,p+'/'+k,name.replace(/\/$/,'')+'/'+k,depth+1);v.blocks+=r.blocks;v.bytes+=r.bytes;}
   if(!f.s&&(n.t==='d'||f.a)&&(f.d===undefined||depth<=+f.d))show(v,name);return v;};
  const v=walk(n,p,x,0);if(f.s)show(v,x);grand+=f.b?v.bytes:v.blocks;});
 if(f.c)o.out((f.h?human(grand*1024):grand)+'\ttotal');return 0;});
def('df',(a,o)=>{const {f}=parseOpts(a,'');const H=f.h||f.H;const si=f.H;
 const rows=[['udev',2004252,0,'/dev'],['tmpfs',402852,1012,'/run'],['/dev/sda1',19480872,6835116,'/'],['tmpfs',2014256,0,'/dev/shm'],['tmpfs',5120,8,'/run/lock'],['tmpfs',402848,96,'/run/user/1001'],['partage',487358460,301254880,'/media/sf_partage']];
 const fm=v=>H?human(v*1024,si):String(v);
 o.out(`Sys. de fichiers ${H?'Taille':'1K-blocs'} ${H?'Utilisé':'Utilisé'} ${H?'Dispo':'Disponible'} Uti% Monté sur`);
 rows.forEach(([n,t,u,m])=>o.out(`${n.padEnd(16)} ${fm(t).padStart(8)} ${fm(u).padStart(7)} ${fm(t-u).padStart(10)} ${String(Math.round(u/t*100)).padStart(3)}% ${m}`));return 0;});
def('mount',(a,o)=>{if(a.length&&!isRoot()){o.err('mount: seul root peut faire cela.');return 1;}if(a.length)return 0;
 o.out('sysfs on /sys type sysfs (rw,nosuid,nodev,noexec,relatime)\nproc on /proc type proc (rw,nosuid,nodev,noexec,relatime)\nudev on /dev type devtmpfs (rw,nosuid,relatime,size=2004252k,mode=755)\ndevpts on /dev/pts type devpts (rw,nosuid,noexec,relatime,gid=5,mode=620,ptmxmode=000)\ntmpfs on /run type tmpfs (rw,nosuid,nodev,noexec,relatime,size=402856k,mode=755)\n/dev/sda1 on / type ext4 (rw,relatime,errors=remount-ro)\ntmpfs on /dev/shm type tmpfs (rw,nosuid,nodev)\npartage on /media/sf_partage type vboxsf (rw,nodev,relatime,iocharset=utf8,uid=0,gid=997,dmode=0770,fmode=0770,tag=VBoxAutomounter)');return 0;});
def('umount',(a,o)=>{if(!isRoot()){o.err('umount: seul root peut faire cela.');return 1;}return 0;});
def('lsblk',(a,o)=>{o.out('NAME   MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS\nsda      8:0    0   20G  0 disk \n├─sda1   8:1    0   19G  0 part /\n├─sda2   8:2    0    1K  0 part \n└─sda5   8:5    0 1022M  0 part [SWAP]\nsr0     11:0    1 1024M  0 rom  ');return 0;});
def('fdisk',(a,o)=>{if(!isRoot()){o.err("fdisk: impossible d'ouvrir /dev/sda: Permission non accordée");return 1;}
 o.out('Disque /dev/sda : 20 GiB, 21474836480 octets, 41943040 secteurs\nModèle de disque : VBOX HARDDISK\nUnités : secteur de 1 × 512 = 512 octets\nType d\'étiquette de disque : dos\n\nPériphérique Amorçage    Début      Fin  Secteurs Taille Id Type\n/dev/sda1    *            2048 39845887 39843840    19G 83 Linux\n/dev/sda2             39847934 41940991  2093058  1022M  5 Étendue\n/dev/sda5             39847936 41940991  2093056  1022M 82 partition d\'échange Linux / Solaris');return 0;});
def('find',(a,o)=>{
 let i=0;const starts=[];while(i<a.length&&!a[i].startsWith('-')&&a[i]!=='!'&&a[i]!=='(')starts.push(a[i++]);if(!starts.length)starts.push('.');
 const tests=[];while(i<a.length){const x=a[i++];if(x==='-name'||x==='-iname')tests.push({k:x,v:a[i++]});else if(x==='-type')tests.push({k:x,v:a[i++]});else if(x==='-user')tests.push({k:x,v:a[i++]});else if(x==='-perm')tests.push({k:x,v:a[i++]});else if(x==='-maxdepth')tests.push({k:x,v:+a[i++]});else if(x==='-empty')tests.push({k:x});else if(x==='-print');else{o.err(`find: prédicat inconnu « ${x} »`);return 1;}}
 const md=tests.find(t=>t.k==='-maxdepth');let code=0;
 const ok=(n,name)=>tests.every(t=>{if(t.k==='-name'||t.k==='-iname'){const re=new RegExp('^'+globToRe([{s:t.v,q:0}]).re+'$',t.k==='-iname'?'i':'');return re.test(name);}
  if(t.k==='-type')return {f:'f',d:'d',l:'l',c:'c',b:'b'}[t.v]===n.t;if(t.k==='-user')return n.u===t.v;if(t.k==='-perm')return (n.m&0o7777)===parseInt(t.v,8);if(t.k==='-empty')return n.t==='d'?!Object.keys(n.ch).length:!n.c;return true;});
 const walk=(n,shown,name,d)=>{if(ok(n,name))o.out(shown);if(n.t==='d'&&(!md||d<md.v)){if(!can(n,4)||!can(n,1)){o.err(`find: '${shown}': Permission non accordée`);code=1;return;}Object.keys(n.ch).sort(collate).forEach(k=>walk(n.ch[k],shown.replace(/\/$/,'')+'/'+k,k,d+1));}};
 starts.forEach(s=>{const n=get(s,true);if(!n){o.err(`find: '${s}': Aucun fichier ou dossier de ce type`);code=1;return;}walk(n,s,s.split('/').pop()||s,0);});return code;});
def('basename',(a,o)=>{if(!a.length){o.err('basename: opérande manquant');return 1;}let b=a[0].replace(/\/+$/,'').split('/').pop()||'/';if(a[1]&&b.endsWith(a[1])&&b!==a[1])b=b.slice(0,-a[1].length);o.out(b);return 0;});
def('dirname',(a,o)=>{if(!a.length){o.err('dirname: opérande manquant');return 1;}a.forEach(x=>{const s=x.replace(/\/+$/,'');const i=s.lastIndexOf('/');o.out(i<0?'.':i===0?'/':s.slice(0,i));});return 0;});
def('realpath readlink',(a,o)=>{a.filter(x=>!x.startsWith('-')).forEach(x=>{const r=lookup(x);o.out(r&&r.n?r.path:norm(x));});return 0;});

/* ---------- système / utilisateurs ---------- */
def('whoami',(a,o)=>{o.out(me());return 0;});
def('logname',(a,o)=>{o.out(S.stack[0].user);return 0;});
def('id',(a,o)=>{const {f,a:t}=parseOpts(a,'');const u=t[0]||me();const U=S.users[u];if(!U){o.err(`id: '${u}': utilisateur inexistant`);return 1;}
 const gs=t[0]?userGroups(u):effGroups();
 if(f.u){o.out(f.n?u:String(U.uid));return 0;}if(f.g){o.out(f.n?nameOfGid(U.gid):String(U.gid));return 0;}if(f.G){o.out(gs.map(g=>f.n?g:S.groups[g].gid).join(' '));return 0;}
 o.out(`uid=${U.uid}(${u}) gid=${U.gid}(${nameOfGid(U.gid)}) groupes=${gs.map(g=>S.groups[g].gid+'('+g+')').join(',')}`);return 0;});
def('groups',(a,o)=>{if(!a.length){o.out(effGroups().join(' '));return 0;}let c=0;a.forEach(u=>{if(!S.users[u]){o.err(`groups: '${u}': utilisateur inexistant`);c=1;return;}o.out(`${u} : ${userGroups(u).join(' ')}`);});return c;});
def('who',(a,o)=>{const d=new Date();const ts=`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')} 08:02`;
 if(a.includes('am')||a.includes('-m')){o.out(`${S.me.padEnd(8)} pts/0        ${ts} (:0)`);return 0;}
 o.out(`${S.me.padEnd(8)} tty7         ${ts} (:0)\n${S.me.padEnd(8)} pts/0        ${ts} (:0)\n${S.me.padEnd(8)} pts/1        ${ts} (:0)`);return 0;});
def('w',(a,o)=>{o.out(` 17:10:42 up  1:28,  1 user,  load average: 0,08, 0,05, 0,01\nUTIL.    TTY       DE               LOGIN@   IDLE   JCPU   PCPU  QUOI\n${S.me.padEnd(8)} tty7      :0               08:02    1:28m  2.10s  0.05s xfce4-session\n${S.me.padEnd(8)} pts/0     :0               08:05    0.00s  0.03s  0.00s w`);return 0;});
def('tty',(a,o,io)=>{if(!io.stdinTTY){o.out("n'est pas un tty");return 1;}o.out(S.tty);return 0;});
def('mesg',(a,o)=>{if(!a.length){o.out(S.mesg?'is y':'is n');return 0;}if(a[0]==='y'){S.mesg=true;const n=get(S.tty);if(n)n.m|=0o020;}else if(a[0]==='n'){S.mesg=false;const n=get(S.tty);if(n)n.m&=~0o020;}else{o.err('mesg: argument incorrect');return 2;}return 0;});
def('write',(a,o,io,ctx)=>{if(!a.length){o.err('utilisation : write utilisateur [tty]');return 1;}if(!S.users[a[0]]){o.err(`write: ${a[0]} n'est pas connecté`);return 1;}const txt=needStdin(io,ctx);
 io.events.push({fd:1,s:`[affiché sur le terminal ${a[1]||'pts/1'} de ${a[0]}]\nMessage de ${me()}@debian13-lycee sur pts/0 à 17:10 ...\n${txt}EOF\n`,cls:'other'});return 0;});
def('wall',(a,o,io,ctx)=>{const txt=a.length?a.join(' ')+'\n':needStdin(io,ctx);io.events.push({fd:1,s:`\nMessage de diffusion de ${me()}@debian13-lycee (pts/0) (${new Date().toLocaleString('fr-FR',{weekday:'short',day:'2-digit',month:'short',hour:'2-digit',minute:'2-digit'})}) :\n\n${txt}\n`,cls:'other'});return 0;});
def('date',(a,o)=>{const d=new Date();if(a[0]&&a[0].startsWith('+')){const f=a[0].slice(1);o.out(f.replace(/%([dmYHMSjAaBby%F])/g,(m,c)=>({d:String(d.getDate()).padStart(2,'0'),m:String(d.getMonth()+1).padStart(2,'0'),Y:d.getFullYear(),H:String(d.getHours()).padStart(2,'0'),M:String(d.getMinutes()).padStart(2,'0'),S:String(d.getSeconds()).padStart(2,'0'),A:d.toLocaleDateString('fr-FR',{weekday:'long'}),a:d.toLocaleDateString('fr-FR',{weekday:'short'}),B:d.toLocaleDateString('fr-FR',{month:'long'}),b:MOIS[d.getMonth()],y:String(d.getFullYear()).slice(2),F:d.toISOString().slice(0,10),'%':'%'}[c])));return 0;}
 o.out(d.toLocaleDateString('fr-FR',{weekday:'short',day:'numeric',month:'short',year:'numeric'})+' '+d.toLocaleTimeString('fr-FR')+' CET');return 0;});
def('cal ncal',(a,o)=>{const d=new Date();const y=+(a[1]||d.getFullYear()),m=a[0]?+a[0]-1:d.getMonth();const first=new Date(y,m,1);const nd=new Date(y,m+1,0).getDate();
 const title=first.toLocaleDateString('fr-FR',{month:'long',year:'numeric'});let s=' '.repeat(Math.max(0,Math.floor((20-title.length)/2)))+title+'\nlu ma me je ve sa di\n';let col=(first.getDay()+6)%7;s+='   '.repeat(col);
 for(let i=1;i<=nd;i++){s+=String(i).padStart(2)+(col===6?'\n':' ');col=(col+1)%7;}o.out(s.replace(/\s+$/,''));return 0;});
def('uname',(a,o)=>{const {f}=parseOpts(a,'');if(f.a){o.out('Linux debian13-lycee 6.12.48-amd64 #1 SMP PREEMPT_DYNAMIC Debian 6.12.48-1 (2025-09-20) x86_64 GNU/Linux');return 0;}
 const r=[];if(f.s||!Object.keys(f).length)r.push('Linux');if(f.n)r.push('debian13-lycee');if(f.r)r.push('6.12.48-amd64');if(f.v)r.push('#1 SMP PREEMPT_DYNAMIC Debian 6.12.48-1');if(f.m)r.push('x86_64');if(f.o)r.push('GNU/Linux');o.out(r.join(' '));return 0;});
def('hostname',(a,o)=>{if(a[0]==='-I'){o.out('10.0.2.15 ');return 0;}if(a[0]&&!a[0].startsWith('-')){if(!isRoot()){o.err('hostname: you must be root to change the host name');return 1;}return 0;}o.out('debian13-lycee');return 0;});
def('lsb_release',(a,o)=>{o.out('Distributor ID:\tDebian\nDescription:\tDebian GNU/Linux 13 (trixie)\nRelease:\t13\nCodename:\ttrixie');return 0;});
def('uptime',(a,o)=>{o.out(' 17:10:42 up  1:28,  1 user,  load average: 0,08, 0,05, 0,01');return 0;});
def('free',(a,o)=>{const h=a.includes('-h');o.out(h?'               total       utilisé      libre     partagé tamp/cache   disponible\nMem:           3,8Gi       1,1Gi       2,2Gi        12Mi       780Mi       2,7Gi\nÉchange:      1021Mi          0B      1021Mi':'               total       utilisé      libre     partagé tamp/cache   disponible\nMem:         4028524     1142300     2311856       12484      798368     2886224\nÉchange:     1046524           0     1046524');return 0;});
def('ps',(a,o)=>{const all=a.some(x=>/a|e|x/.test(x));if(!all){o.out('    PID TTY          TIME CMD\n   2211 pts/0    00:00:00 bash\n   2408 pts/0    00:00:00 ps');return 0;}
 o.out('UID          PID    PPID  C STIME TTY          TIME CMD\nroot           1       0  0 08:01 ?        00:00:01 /sbin/init\nroot         412       1  0 08:01 ?        00:00:00 /usr/sbin/cron -f\nroot         455       1  0 08:01 ?        00:00:00 /usr/sbin/sshd -D\nroot         601       1  0 08:01 ?        00:00:00 /usr/sbin/lightdm\n'+S.me.padEnd(8)+'    1120     601  0 08:02 ?        00:00:02 xfce4-session\n'+S.me.padEnd(8)+'    2205    1120  0 08:05 ?        00:00:01 xfce4-terminal\n'+S.me.padEnd(8)+'    2211    2205  0 08:05 pts/0    00:00:00 bash\n'+S.me.padEnd(8)+'    2408    2211  0 17:10 pts/0    00:00:00 ps -ef');return 0;});
def('top htop',(a,o)=>{o.out('top - 17:10:42 up  1:28,  1 user,  load average: 0,08, 0,05, 0,01\nTâches: 142 total,   1 en cours, 141 en veille\n%Cpu(s):  1,2 ut,  0,4 sy,  0,0 ni, 98,3 id\nMiB Mém :   3934,1 total,   2257,7 libr,   1115,5 util\n\n    PID UTIL.     PR  NI    VIRT    RES  %CPU  %MEM  COM.\n   1120 '+S.me.padEnd(9)+'20   0  345612  45120   0,7   1,1 xfce4-session\n      1 root      20   0  167420  12960   0,0   0,3 systemd\n(simulation : top s\'actualise en continu, on quitte avec q)');return 0;});
def('kill',(a,o)=>{if(a[0]==='-l'){o.out(' 1) SIGHUP\t 2) SIGINT\t 3) SIGQUIT\t 9) SIGKILL\t15) SIGTERM\t18) SIGCONT\t19) SIGSTOP');return 0;}const pid=a.filter(x=>!x.startsWith('-'))[0];if(!pid){o.err('kill : utilisation : kill [-s sigspec | -n signum | -sigspec] pid | jobspec ...');return 2;}if(pid==='1'||pid==='412'){o.err(`-bash: kill: (${pid}) - Opération non permise`);return 1;}if(pid==='2211'){o.out('(simulation) le bash serait tué → le terminal se fermerait');return 0;}o.err(`-bash: kill: (${pid}) - Aucun processus de ce type`);return 1;});
def('sleep wait',(a,o)=>0);
def('true',()=>0);def('false',()=>1);def(':',()=>0);
def('clear reset',(a,o,io)=>{io.events.push({fd:1,s:'',clear:true,cls:'__clear'});return 0;});
def('env printenv',(a,o)=>{const e=cur().env;if(a.length){a.forEach(k=>{if(e[k]!==undefined)o.out(e[k]);});return e[a[0]]!==undefined?0:1;}Object.keys(e).forEach(k=>{if(e[k]!==undefined&&k!=='PS1'&&k!=='LC_COLLATE')o.out(k+'='+e[k]);});return 0;});
def('export',(a,o)=>{if(!a.length||a[0]==='-p'){Object.keys(cur().env).forEach(k=>o.out(`declare -x ${k}="${cur().env[k]}"`));return 0;}a.forEach(x=>{const i=x.indexOf('=');if(i>0)cur().env[x.slice(0,i)]=x.slice(i+1);});return 0;});
def('set',(a,o)=>{if(!a.length){Object.keys(cur().env).sort().forEach(k=>o.out(`${k}=${/\s/.test(cur().env[k])?"'"+cur().env[k]+"'":cur().env[k]}`));return 0;}return 0;});
def('unset',(a,o)=>{a.forEach(k=>delete cur().env[k]);return 0;});
def('alias',(a,o)=>{if(!a.length){Object.entries(S.aliases).forEach(([k,v])=>o.out(`alias ${k}='${v}'`));return 0;}let c=0;a.forEach(x=>{const i=x.indexOf('=');if(i<0){if(S.aliases[x])o.out(`alias ${x}='${S.aliases[x]}'`);else{o.err(`-bash: alias: ${x} : non trouvé`);c=1;}}else S.aliases[x.slice(0,i)]=x.slice(i+1);});return c;});
def('unalias',(a,o)=>{a.forEach(k=>{if(k==='-a')S.aliases={};else delete S.aliases[k];});return 0;});
def('shopt',(a,o)=>{const {f,a:t}=parseOpts(a,'');if(!t.length){Object.entries(S.shopt).forEach(([k,v])=>o.out(k.padEnd(16)+(v?'on':'off')));return 0;}
 let c=0;t.forEach(k=>{if(!(k in S.shopt)&&!['histappend','checkwinsize','expand_aliases','nullglob','xpg_echo','cdspell'].includes(k)){o.err(`-bash: shopt: ${k} : nom d'option shell non valable`);c=1;return;}if(f.s)S.shopt[k]=true;else if(f.u)S.shopt[k]=false;else o.out(k.padEnd(16)+(S.shopt[k]?'on':'off'));});return c;});
def('history',(a,o)=>{if(a[0]==='-c'){S.history=[];return 0;}const n=a[0]?+a[0]:S.history.length;S.history.slice(-n).forEach((h,i,arr)=>o.out(String(S.history.length-arr.length+i+1).padStart(5)+'  '+h));return 0;});
def('read',(a,o,io,ctx)=>{const v=io.stdinTTY?ask(ctx,''):lines(io.stdin)[0]||'';const names=a.filter(x=>!x.startsWith('-'));const parts=v.split(/\s+/);(names.length?names:['REPLY']).forEach((n,i,arr)=>cur().env[n]=i===arr.length-1?parts.slice(i).join(' '):parts[i]||'');return 0;});
def('source .',(a,o)=>{const n=get(a[0]||'');if(!n){o.err(`-bash: ${a[0]}: Aucun fichier ou dossier de ce type`);return 1;}return 0;});
def('enable',(a,o)=>{o.out('enable cd\nenable echo\nenable pwd\nenable type\nenable umask\n...');return 0;});
def('test [',(a,o)=>{let x=a.slice();if(x[x.length-1]===']')x.pop();if(x[0]==='!'){return CMDS.test(x.slice(1),o)?0:1;}
 if(x.length===2){const n=get(x[1]);return {'-e':!!n,'-f':n&&n.t==='f','-d':n&&n.t==='d','-r':n&&can(n,4),'-w':n&&can(n,2),'-x':n&&can(n,1),'-s':n&&size(n,norm(x[1]))>0,'-z':x[1]==='','-n':x[1]!==''}[x[0]]?0:1;}
 if(x.length===3){const [p,op,q]=x;return ({'=':p===q,'==':p===q,'!=':p!==q,'-eq':+p===+q,'-ne':+p!==+q,'-lt':+p<+q,'-le':+p<=+q,'-gt':+p>+q,'-ge':+p>=+q}[op])?0:1;}
 return x.length===1&&x[0]!==''?0:1;});
def('jobs bg fg',(a,o)=>0);

/* ---------- aide ---------- */
def('type',(a,o)=>{const {f,a:t}=parseOpts(a,'');let code=0;
 t.forEach(w=>{const res=[];
  if(S.aliases[w]&&!f.P)res.push(['alias',`${w} est un alias vers « ${S.aliases[w]} »`]);
  if(KEYWORDS.includes(w)&&!f.P)res.push(['keyword',`${w} est un mot-clé du shell`]);
  if(BUILTINS.includes(w)&&!f.P)res.push(['builtin',`${w} est une primitive du shell`]);
  pathFind(w,true).forEach(p=>res.push(['file',`${w} est ${p}`,p]));
  if(!res.length){if(!f.t&&!f.p&&!f.P)o.err(`-bash: type: ${w} : non trouvé`);code=1;return;}
  const list=f.a?res:[res[0]];
  list.forEach(r=>{if(f.t)o.out(r[0]);else if(f.p||f.P){if(r[0]==='file')o.out(r[2]);}else o.out(r[1]);});
 });return code;});
function pathFind(w,all){
 if(w.includes('/')){const n=get(w);return n&&n.t==='f'?[w]:[];}
 const res=[];for(const d of (cur().env.PATH||'').split(':')){if(!d)continue;const r=lookup(d+'/'+w);if(r&&r.n&&r.n.t==='f'&&(r.n.m&0o111)){res.push(d+'/'+w);if(!all)break;}}return res;}
def('which',(a,o)=>{const {f,a:t}=parseOpts(a,'');let c=0;t.forEach(w=>{const r=pathFind(w,f.a);if(!r.length)c=1;(f.a?r:r.slice(0,1)).forEach(p=>o.out(p));});return c;});
def('whereis',(a,o)=>{const {f,a:t}=parseOpts(a,'');t.forEach(w=>{const b=[...EXT_BIN.includes(w)?['/usr/bin/'+w]:[],...EXT_SBIN.includes(w)?['/usr/sbin/'+w]:[]];const m=MAN[w]?['/usr/share/man/man'+(MAN[w].s||1)+'/'+w+'.'+(MAN[w].s||1)+'.gz']:[];
 const parts=f.b?b:f.m?m:[...b,...m];o.out(`${w}:${parts.length?' '+parts.join(' '):''}`);});return 0;});
def('help',(a,o)=>{
 if(!a.length){o.out(HELP._);return 0;}
 let c=0;a.filter(x=>x!=='-s').forEach(k=>{if(HELP[k])o.out(a[0]==='-s'?HELP[k].split('\n')[0]:HELP[k]);else{o.err(`-bash: help: aucune rubrique d'aide ne correspond à « ${k} ». Essayez « help help », « man -k ${k} » ou « info ${k} ».`);c=1;}});return c;});
def('man info',(a,o,io)=>{
 const {f,a:t}=parseOpts(a,'k:f:');
 if(f.k){return CMDS.apropos([f.k],o);}if(f.f){return CMDS.whatis([f.f],o);}
 let sec=null;if(/^\d$/.test(t[0]))sec=t.shift();
 if(!t.length){o.err("Quelle page de manuel voulez-vous ?\nPar exemple, essayez « man man ».");return 1;}
 const w=t[0];const m=MAN[w];
 if(!m||(sec&&sec!=String(m.s||1)&&!(w==='kill'&&sec==='2'))){o.err(`Il n'y a pas de page de manuel pour ${w}${sec?' dans la section '+sec:''}.`);return 16;}
 if(w==='kill'&&sec==='2'){o.out('KILL(2)                Manuel du programmeur Linux                KILL(2)\n\nNOM\n       kill - Envoyer un signal à un processus\n\nSYNOPSIS\n       #include <signal.h>\n       int kill(pid_t pid, int sig);\n\nDESCRIPTION\n       L\'appel système kill() envoie un signal à un processus (section 2 = appels système).');return 0;}
 const W=w.toUpperCase()+'('+(m.s||1)+')';
 o.out(`${W.padEnd(30)}${(m.s==8?'Administration système':'Commandes').padEnd(25)}${W}\n\nNOM\n       ${w} - ${m.d}\n\nSYNOPSIS\n       ${m.syn||w+' [OPTION]... [FICHIER]...'}\n\nDESCRIPTION\n${(m.o||[]).map(x=>'       '+x[0]+'\n              '+x[1]).join('\n\n')}${m.x?'\n\nNOTES\n       '+m.x:''}\n\nVOIR AUSSI\n       ${m.see||'info '+w}`);
 if(io.stdoutTTY)io.events.push({fd:1,s:'Manual page '+w+'('+(m.s||1)+') line 1 (press h for help or q to quit) — simulé : Espace / b / g / G / q\n',cls:'hint'});
 return 0;});
def('whatis',(a,o)=>{let c=0;a.forEach(w=>{if(MAN[w])o.out(`${w.padEnd(15)}(${MAN[w].s||1})  - ${MAN[w].d}`);else{o.out(`${w}: rien d'adéquat.`);c=16;}});return c;});
def('apropos',(a,o)=>{let re;try{re=new RegExp(a.filter(x=>!x.startsWith('-')).join('|'),'i');}catch(e){return 1;}let n=0;Object.entries(MAN).forEach(([k,v])=>{if(re.test(k)||re.test(v.d)){o.out(`${k.padEnd(15)}(${v.s||1})  - ${v.d}`);n++;}});if(!n){o.out(`${a[0]}: rien d'adéquat.`);return 16;}return 0;});
def('makewhatis mandb',(a,o)=>{o.out('Purge des anciennes entrées de la base de données dans /usr/share/man...\nTraitement des pages de manuel sous /usr/share/man...\n142 pages de manuel ont été ajoutées.');return 0;});

/* ---------- éditeurs / appli graphiques ---------- */
def('nano pico mousepad vi vim gedit geany',(a,o,io,ctx,cmdname)=>{
 const t=a.filter(x=>!x.startsWith('-'));const name=t[0];
 if(cmdname==='vi'||cmdname==='vim'){o.out('(simulation) vi n\'est pas simulé ici : utilise nano (comme en TP). Pour quitter vi pour de vrai : Échap puis :q! Entrée');return 0;}
 const p=name?norm(name):null;let n=p?get(p):null;
 if(p){const r=lookup(p);if(r&&r.denied){io.events.push({fd:1,s:'',editor:{path:p,name,text:'',ro:true,err:`[ Le répertoire '${parentOf(p).dir}' n'est pas accessible ]`}});return 0;}}
 let err=null,txt='';
 if(n&&n.t==='d'){err=`[ « ${name} » est un répertoire ]`;}
 else if(n&&!can(n,4)){err=`[ Erreur de lecture de ${name} : Permission non accordée ]`;}
 else if(n)txt=content(n,p);
 io.events.push({fd:1,s:'',editor:{path:p,name:name||'',text:txt,err,isNew:!n,ro:n&&!can(n,2)}});return 0;});
def('thunar nautilus xdg-open firefox synaptic',(a,o,io,ctx,cmdname)=>{o.out(`(simulation) ${cmdname} ouvrirait une fenêtre graphique${isRoot()?' avec les droits root':''}. Le terminal reste bloqué tant que la fenêtre est ouverte (sauf si lancé avec &).`);return 0;});
def('bash sh dash',(a,o)=>{if(a[0]==='--version'){o.out('GNU bash, version 5.2.37(1)-release (x86_64-pc-linux-gnu)\nCopyright (C) 2022 Free Software Foundation, Inc.');return 0;}if(a[0]==='-c'){return 0;}o.out('(simulation) un nouveau shell bash serait lancé (tape exit pour en sortir) — ici on reste dans le même.');return 0;});
def('ip',(a,o)=>{if(a[0]==='a'||a[0]==='addr'||a[0]==='address'){o.out('1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN\n    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00\n    inet 127.0.0.1/8 scope host lo\n2: enp0s3: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc fq_codel state UP\n    link/ether 08:00:27:3a:5c:11 brd ff:ff:ff:ff:ff:ff\n    inet 10.0.2.15/24 brd 10.0.2.255 scope global dynamic enp0s3');return 0;}
 if(a[0]==='r'||a[0]==='route'){o.out('default via 10.0.2.2 dev enp0s3 proto dhcp metric 100\n10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15');return 0;}o.err('Usage: ip [ OPTIONS ] OBJECT { COMMAND | help }');return 1;});
def('ifconfig',(a,o)=>{o.err('-bash: ifconfig : commande introuvable (remplacée par « ip a » sous Debian ; paquet net-tools)');return 127;});
def('ping',(a,o)=>{const h=a.filter(x=>!x.startsWith('-')&&!/^\d+$/.test(x))[0];if(!h){o.err('ping: usage error: Destination address required');return 1;}const c=+(a[a.indexOf('-c')+1])||4;
 o.out(`PING ${h} (${/^\d/.test(h)?h:'151.101.2.132'}) 56(84) bytes of data.`);for(let i=1;i<=c;i++)o.out(`64 bytes from ${/^\d/.test(h)?h:'151.101.2.132'}: icmp_seq=${i} ttl=55 time=${(12+Math.random()*4).toFixed(1)} ms`);o.out(`\n--- ${h} ping statistics ---\n${c} packets transmitted, ${c} received, 0% packet loss`);if(!a.includes('-c'))o.out('(simulation : sans -c, ping tourne jusqu\'à Ctrl+C)');return 0;});
def('apt apt-get',(a,o)=>{if(!isRoot()){o.err('E: Impossible d\'ouvrir le fichier verrou /var/lib/dpkg/lock-frontend - open (13: Permission non accordée)\nE: Impossible d\'obtenir le verrou de dpkg (/var/lib/dpkg/lock-frontend). Avez-vous les droits du superutilisateur ?');return 100;}
 if(a[0]==='update'){o.out('Atteint :1 http://deb.debian.org/debian trixie InRelease\nAtteint :2 http://security.debian.org/debian-security trixie-security InRelease\nLecture des listes de paquets... Fait\nTous les paquets sont à jour.');return 0;}
 if(a[0]==='install'){const p=a.slice(1).filter(x=>!x.startsWith('-'));o.out('Lecture des listes de paquets... Fait\nConstruction de l\'arbre des dépendances... Fait\nLes NOUVEAUX paquets suivants seront installés :\n  '+p.join(' ')+`\n0 mis à jour, ${p.length} nouvellement installés, 0 à enlever et 0 non mis à jour.\nParamétrage de ${p.join(', ')} ... (simulation)`);return 0;}
 if(a[0]==='upgrade'||a[0]==='full-upgrade'){o.out('Calcul de la mise à jour... Fait\n0 mis à jour, 0 nouvellement installés, 0 à enlever et 0 non mis à jour.');return 0;}
 if(a[0]==='remove'||a[0]==='purge'){o.out('Les paquets suivants seront ENLEVÉS :\n  '+a.slice(1).join(' ')+'\n(simulation)');return 0;}
 o.out('apt 3.0 (amd64)\nUsage: apt [options] commande\nCommandes : update, upgrade, install, remove, purge, search, show, list');return 0;});
def('update-ca-certificates',(a,o)=>{if(!isRoot()){o.err('Permission non accordée');return 1;}o.out('Updating certificates in /etc/ssl/certs...\n1 added, 0 removed; done.\nRunning hooks in /etc/ca-certificates/update.d...\ndone.');return 0;});
def('shutdown reboot poweroff halt',(a,o)=>{if(!isRoot()){o.err('Call to PowerOff failed: Access denied (en simulation : il faut être root)');return 1;}o.out('(simulation) La machine s\'éteindrait / redémarrerait.');return 0;});
def('dmesg',(a,o)=>{if(!isRoot()){o.err("dmesg: échec de lecture du tampon noyau: Opération non permise");return 1;}o.out('[    0.000000] Linux version 6.12.48-amd64\n[    1.204411] vboxguest: Successfully loaded version 7.1');return 0;});
def('sorties',(a,o,io)=>{for(let i=0;i<2;i++){io.events.push({fd:1,s:'Cette ligne a été écrite sur la sortie standard\n'});io.events.push({fd:2,s:"Cette ligne a été écrite sur la sortie d'erreur\n"});}return 0;});

/* ---------- comptes ---------- */
function needRootCmd(o,name){if(!isRoot()){o.err(`${name}: Seul le superutilisateur peut exécuter cette commande.`);return true;}return false;}
function nextUid(sys){const used=Object.values(S.users).map(u=>u.uid);let u=sys?100:1000;while(used.includes(u)||(!sys&&u<1002&&used.includes(u)))u++;while(used.includes(u))u++;return u;}
function nextGid(sys){const used=Object.values(S.groups).map(g=>g.gid);let g=sys?100:1000;while(used.includes(g))g++;return g;}
function createHome(user,home,skel,mode){
 const pr=parentOf(home);let par=get(pr.dir);
 if(!par){CMDS.mkdir(['-p',pr.dir],{out(){},err(){},raw(){}});par=get(pr.dir);}
 const h=D(mode||0o700,user,nameOfGid(S.users[user].gid));h.mt=Date.now();
 if(skel){const sk=get('/etc/skel');Object.entries(sk.ch).forEach(([k,v])=>{const c=JSON.parse(JSON.stringify(v));const own=x=>{x.u=user;x.g=nameOfGid(S.users[user].gid);if(x.ch)Object.values(x.ch).forEach(own);};own(c);h.ch[k]=c;});
  ['Bureau','Documents','Images','Musique','Public','Modèles','Téléchargements','Vidéos'].forEach(d=>{if(!h.ch[d])h.ch[d]=D(0o755,user,nameOfGid(S.users[user].gid));});}
 par.ch[pr.name]=h;return h;}
def('adduser',(a,o,io,ctx)=>{
 if(needRootCmd(o,'adduser'))return 1;
 const {f,a:t}=parseOpts(a,'');
 if(!t.length){o.err('adduser: Un seul ou deux noms sont permis.');return 1;}
 if(t.length===2){const [u,g]=t;if(!S.users[u]){o.err(`adduser: L'utilisateur « ${u} » n'existe pas.`);return 1;}if(!S.groups[g]){o.err(`adduser: Le groupe « ${g} » n'existe pas.`);return 1;}
  if(S.groups[g].m.includes(u)){o.out(`adduser: L'utilisateur « ${u} » appartient déjà au groupe « ${g} ».`);return 0;}
  o.out(`info: Ajout de l'utilisateur « ${u} » au groupe « ${g} »...`);S.groups[g].m.push(u);return 0;}
 const u=t[0];
 if(f['--group']||(f['--system']&&f['--group'])){return CMDS.addgroup(['--system',u],o,io,ctx);}
 if(!/^[a-z_][a-z0-9_-]*$/.test(u)){o.err(`adduser: Veuillez entrer un nom d'utilisateur correspondant à l'expression régulière configurée\npar la variable NAME_REGEX. (lettres minuscules, chiffres, _ et -)`);return 1;}
 if(S.users[u]){o.err(`adduser: L'utilisateur « ${u} » existe déjà.`);return 1;}
 const sys=!!f['--system'];const uid=nextUid(sys);
 let gname=u,gid;
 if(f['--ingroup']){gname=f['--ingroup'];if(!S.groups[gname]){o.err(`adduser: Le groupe « ${gname} » n'existe pas.`);return 1;}gid=S.groups[gname].gid;}
 else if(sys){gid=65534;gname='nogroup';}
 else{gid=uid;if(Object.values(S.groups).some(g=>g.gid===gid))gid=nextGid();}
 let home=f['--home']?(String(f['--home']).replace(/\/$/,'')):'/home/'+u;
 if(f['--home']&&f['--home']!==true&&t[0]){} // --home chemin
 const shell=f['--shell']||(sys?'/usr/sbin/nologin':'/bin/bash');
 o.out(`info: Ajout de l'utilisateur « ${u} » ...`);
 if(!sys&&!f['--ingroup']){o.out(`info: Ajout du nouveau groupe « ${u} » (${gid}) ...`);}
 o.out(`info: Ajout du nouvel utilisateur « ${u} » (${uid}) avec le groupe « ${gname} (${gid}) » ...`);
 if(sys){S.users[u]={uid,gid,gecos:'',home:f['--home']?home:'/nonexistent',shell,pw:'*'};o.out(`info: Pas de création du répertoire personnel « ${S.users[u].home} ».`);return 0;}
 const pw1=ask(ctx,'Nouveau mot de passe : ',true);
 const pw2=ask(ctx,'Retapez le nouveau mot de passe : ',true);
 if(pw1!==pw2){o.err('Les mots de passe ne correspondent pas.\npasswd : Erreur de manipulation du jeton d\'authentification\npasswd : password unchanged');}
 const full=ask(ctx,`Modifier les informations associées à un utilisateur pour ${u}\nEntrer la nouvelle valeur, ou appuyer sur ENTER pour la valeur par défaut\n\tNOM []: `);
 const room=ask(ctx,'\tNuméro de chambre []: ');const wp=ask(ctx,'\tTéléphone professionnel []: ');const hp=ask(ctx,'\tTéléphone personnel []: ');const other=ask(ctx,'\tAutre []: ');
 const ok=ask(ctx,'Cette information est-elle correcte ? [O/n] ');
 if(!S.groups[gname])S.groups[gname]={gid,m:[]};
 S.users[u]={uid,gid,gecos:[full,room,wp,hp,other].join(',').replace(/,+$/,'')+',,,'.slice(0,[full,room,wp,hp,other].join(',').length>4?99:3),home,shell,pw:pw1===pw2?pw1:'!'};
 S.users[u].gecos=[full,room,wp,hp].join(',')+(other?','+other:'');
 if(get(home)){o.out(`info: Le répertoire personnel « ${home} » existe déjà. Pas de copie depuis « /etc/skel ».`);}
 else{o.out(`info: Création du répertoire personnel « ${home} » ...\ninfo: Copie des fichiers depuis « /etc/skel » ...`);createHome(u,home,true,0o700);}
 o.out(`info: Ajout du nouvel utilisateur « ${u} » aux groupes supplémentaires « users » ...\ninfo: Ajout de l'utilisateur « ${u} » au groupe « users » ...`);
 S.groups.users.m.push(u);
 return 0;});
def('useradd',(a,o)=>{
 if(needRootCmd(o,'useradd'))return 1;
 const {f,a:t}=parseOpts(a,'s:d:b:g:G:c:u:');
 if(f.D){o.out(`GROUP=100\nHOME=/home\nINACTIVE=-1\nEXPIRE=\nSHELL=/bin/sh\nSKEL=/etc/skel\nCREATE_MAIL_SPOOL=no\nLOG_INIT=yes`);return 0;}
 const u=t[0];if(!u){o.err('Utilisation : useradd [options] IDENTIFIANT\n       useradd -D');return 2;}
 if(S.users[u]){o.err(`useradd : l'utilisateur « ${u} » existe déjà`);return 9;}
 const uid=f.u?+f.u:nextUid();let gid=uid,gname=u;
 if(f.g){if(!S.groups[f.g]){o.err(`useradd : le groupe « ${f.g} » n'existe pas`);return 6;}gname=f.g;gid=S.groups[f.g].gid;}else S.groups[u]={gid,m:[]};
 const home=f.d||((f.b||'/home').replace(/\/$/,'')+'/'+u);
 if(f.b&&!get(f.b)){o.err(`useradd : le répertoire de base « ${f.b} » n'existe pas\nuseradd : impossible de créer le répertoire ${home}`);if(!f.g)delete S.groups[u];return 12;}
 S.users[u]={uid,gid,gecos:f.c||'',home,shell:f.s||'/bin/sh',pw:'!'};
 if(f.G)f.G.split(',').forEach(g=>{if(S.groups[g])S.groups[g].m.push(u);});
 if(f.m)createHome(u,home,true,0o700);
 return 0;});
def('deluser',(a,o)=>{if(needRootCmd(o,'deluser'))return 1;const {f,a:t}=parseOpts(a,'');
 if(t.length===2){const [u,g]=t;if(!S.groups[g]||!S.groups[g].m.includes(u)){o.err(`deluser: L'utilisateur « ${u} » n'appartient pas au groupe « ${g} ».`);return 6;}o.out(`info: Retrait de l'utilisateur « ${u} » du groupe « ${g} » ...`);S.groups[g].m=S.groups[g].m.filter(x=>x!==u);return 0;}
 const u=t[0];if(!u||!S.users[u]){o.err(`deluser: L'utilisateur « ${u} » n'existe pas.`);return 2;}if(u==='root'){o.err('deluser: Vous ne pouvez pas supprimer le compte root.');return 1;}
 if(S.stack.some(x=>x.user===u)){o.err(`userdel: user ${u} is currently used by process 2211`);return 8;}
 o.out('info: Recherche des fichiers à sauvegarder ou à supprimer ...');
 if(f['--remove-home']||f['--remove-all-files']){o.out('info: Suppression des fichiers ...');const h=S.users[u].home;const pr=parentOf(h);const par=get(pr.dir);if(par)delete par.ch[pr.name];
  if(f['--remove-all-files']){const walk=(n)=>{if(n.t==='d')for(const [k,c] of Object.entries(n.ch)){if(c.u===u)delete n.ch[k];else walk(c);}};walk(S.fs);}}
 o.out(`info: Suppression de l'utilisateur « ${u} » ...`);
 const prim=nameOfGid(S.users[u].gid);delete S.users[u];Object.values(S.groups).forEach(g=>g.m=g.m.filter(x=>x!==u));
 if(S.groups[prim]&&prim===u&&!Object.values(S.users).some(x=>x.gid===S.groups[prim].gid)){delete S.groups[prim];o.out(`info: Suppression du groupe « ${prim} » (sans membre) ...`);}
 return 0;});
def('userdel',(a,o)=>{if(needRootCmd(o,'userdel'))return 1;const {f,a:t}=parseOpts(a,'');const u=t[0];if(!S.users[u]){o.err(`userdel : l'utilisateur « ${u} » n'existe pas`);return 6;}
 if(S.stack.some(x=>x.user===u)){o.err(`userdel: user ${u} is currently used by process 2211`);return 8;}
 if(f.r){const h=S.users[u].home;const pr=parentOf(h);const par=get(pr.dir);if(par)delete par.ch[pr.name];}
 const prim=nameOfGid(S.users[u].gid);delete S.users[u];Object.values(S.groups).forEach(g=>g.m=g.m.filter(x=>x!==u));if(prim===u)delete S.groups[prim];return 0;});
def('addgroup',(a,o)=>{if(needRootCmd(o,'addgroup'))return 1;const {f,a:t}=parseOpts(a,'');
 if(t.length===2)return CMDS.adduser(t,o);
 const g=t[0];if(!g){o.err('addgroup: Un seul nom est permis.');return 1;}if(S.groups[g]){o.err(`addgroup: Le groupe « ${g} » existe déjà.`);return 1;}
 const gid=f['--gid']?+f['--gid']:nextGid(!!f['--system']);o.out(`info: Ajout du groupe « ${g} » (GID ${gid}) ...`);S.groups[g]={gid,m:[]};return 0;});
def('groupadd',(a,o)=>{if(needRootCmd(o,'groupadd'))return 1;const {f,a:t}=parseOpts(a,'g:');const g=t[0];if(!g){o.err('Utilisation : groupadd [options] GROUPE');return 2;}if(S.groups[g]){o.err(`groupadd : le groupe « ${g} » existe déjà`);return 9;}S.groups[g]={gid:f.g?+f.g:nextGid(!!f.r),m:[]};return 0;});
def('delgroup groupdel',(a,o,io,ctx,cmdname)=>{if(needRootCmd(o,cmdname))return 1;const t=a.filter(x=>!x.startsWith('-'));
 if(t.length===2&&cmdname==='delgroup')return CMDS.deluser(t,o);
 const g=t[0];if(!S.groups[g]){o.err(cmdname==='delgroup'?`delgroup: Le groupe « ${g} » n'existe pas.`:`groupdel : le groupe « ${g} » n'existe pas`);return 6;}
 const prim=Object.entries(S.users).find(([n,u])=>u.gid===S.groups[g].gid);if(prim){o.err(cmdname==='delgroup'?`delgroup: « ${g} » est encore le groupe primaire de « ${prim[0]} ».`:`groupdel : impossible de supprimer le groupe primaire de l'utilisateur « ${prim[0]} »`);return 8;}
 if(cmdname==='delgroup')o.out(`info: Suppression du groupe « ${g} » ...`);delete S.groups[g];return 0;});
def('usermod',(a,o)=>{if(needRootCmd(o,'usermod'))return 1;const {f,a:t}=parseOpts(a,'G:g:s:d:c:l:');const u=t[0];if(!S.users[u]){o.err(`usermod : l'utilisateur « ${u} » n'existe pas`);return 6;}
 if(f.G){if(!f.a)Object.values(S.groups).forEach(g=>g.m=g.m.filter(x=>x!==u));f.G.split(',').forEach(g=>{if(!S.groups[g]){o.err(`usermod : le groupe « ${g} » n'existe pas`);return;}if(!S.groups[g].m.includes(u))S.groups[g].m.push(u);});}
 if(f.g&&S.groups[f.g])S.users[u].gid=S.groups[f.g].gid;if(f.s)S.users[u].shell=f.s;if(f.d)S.users[u].home=f.d;if(f.c)S.users[u].gecos=f.c;if(f.L)S.users[u].lock=true;if(f.U)S.users[u].lock=false;return 0;});
def('grpck pwck',(a,o)=>{if(needRootCmd(o,'grpck'))return 1;return 0;});
def('passwd',(a,o,io,ctx)=>{
 const {f,a:t}=parseOpts(a,'');const u=t[0]||me();
 if(t[0]&&t[0]!==me()&&!isRoot()){o.err(`passwd : Vous ne pouvez pas afficher ou modifier les informations de mot de passe pour ${u}.`);return 1;}
 if(!S.users[u]){o.err(`passwd : l'utilisateur « ${u} » n'existe pas`);return 1;}
 if(f.l){if(!isRoot()){o.err('passwd : Permission non accordée.');return 1;}S.users[u].lock=true;o.out('passwd : informations d\'expiration du mot de passe modifiées.');return 0;}
 if(f.u){if(!isRoot()){o.err('passwd : Permission non accordée.');return 1;}S.users[u].lock=false;o.out('passwd : informations d\'expiration du mot de passe modifiées.');return 0;}
 if(f.d){if(!isRoot()){o.err('passwd : Permission non accordée.');return 1;}S.users[u].pw='';o.out('passwd : informations d\'expiration du mot de passe modifiées.');return 0;}
 if(f.S){const U=S.users[u];o.out(`${u} ${U.lock?'L':U.pw===''?'NP':'P'} 11/26/2026 0 99999 7 -1`);return 0;}
 if(f['--stdin']){o.err('passwd: option non reconnue « --stdin » (n\'existe pas sous Debian ; existe sous Red Hat/CentOS. Sous Debian : echo "toto:motdepasse" | chpasswd)');return 1;}
 if(!isRoot()){const old=ask(ctx,`Changement du mot de passe pour ${u}.\nMot de passe actuel : `,true);if(old!==S.users[u].pw){o.err('passwd : Erreur d\'authentification\npasswd : password unchanged');return 10;}}
 const p1=ask(ctx,'Nouveau mot de passe : ',true);const p2=ask(ctx,'Retapez le nouveau mot de passe : ',true);
 if(p1!==p2){o.err('Les mots de passe ne correspondent pas.\npasswd : Erreur de manipulation du jeton d\'authentification\npasswd : password unchanged');return 10;}
 if(!p1){o.err('Aucun mot de passe n\'a été fourni.\npasswd : Erreur de manipulation du jeton d\'authentification\npasswd : password unchanged');return 10;}
 S.users[u].pw=p1;o.out('passwd : le mot de passe a été mis à jour avec succès');return 0;});
def('chpasswd',(a,o,io,ctx)=>{if(needRootCmd(o,'chpasswd'))return 1;lines(needStdin(io,ctx)).forEach(l=>{const [u,p]=l.split(':');if(S.users[u])S.users[u].pw=p;});return 0;});
def('chsh',(a,o,io,ctx)=>{const {f,a:t}=parseOpts(a,'s:');const u=t[0]||me();if(!S.users[u]){o.err(`chsh : l'utilisateur « ${u} » n'existe pas`);return 1;}if(u!==me()&&!isRoot()){o.err('chsh : vous ne pouvez pas modifier l\'interpréteur de commandes pour '+u+'.');return 1;}
 let sh=f.s;if(!sh){if(!isRoot())ask(ctx,'Mot de passe : ',true);sh=ask(ctx,`Changement d'interpréteur de commandes pour ${u}\nEntrez la nouvelle valeur, ou appuyez sur ENTER pour la valeur par défaut\n\tInterpréteur de connexion [${S.users[u].shell}] : `)||S.users[u].shell;}
 if(!['/bin/sh','/bin/bash','/usr/bin/bash','/bin/dash','/usr/bin/sh','/usr/sbin/nologin','/bin/false'].includes(sh)){o.err(`chsh : ${sh} est un interpréteur de commandes non valable`);return 1;}S.users[u].shell=sh;return 0;});
def('chfn',(a,o,io,ctx)=>{const {f,a:t}=parseOpts(a,'f:r:w:h:o:');const u=t[0]||me();if(!S.users[u]){o.err(`chfn : l'utilisateur « ${u} » n'existe pas`);return 1;}
 if(u!==me()&&!isRoot()){o.err('chfn : Permission non accordée.');return 1;}const g=S.users[u].gecos.split(',');while(g.length<5)g.push('');
 if(f.f||f.r||f.w||f.h||f.o){if(f.f!==undefined)g[0]=f.f;if(f.r!==undefined)g[1]=f.r;if(f.w!==undefined)g[2]=f.w;if(f.h!==undefined)g[3]=f.h;if(f.o!==undefined)g[4]=f.o;}
 else{if(!isRoot())ask(ctx,'Mot de passe : ',true);o.out(`Modification des renseignements concernant l'utilisateur ${u}\nEntrez la nouvelle valeur, ou appuyez sur ENTER pour la valeur par défaut`);
  g[0]=ask(ctx,`\tNOM [${g[0]}]: `)||g[0];g[1]=ask(ctx,`\tNuméro de chambre [${g[1]}]: `)||g[1];g[2]=ask(ctx,`\tTéléphone professionnel [${g[2]}]: `)||g[2];g[3]=ask(ctx,`\tTéléphone personnel [${g[3]}]: `)||g[3];}
 S.users[u].gecos=g.slice(0,4).join(',')+(g[4]?','+g[4]:'');return 0;});
def('su',(a,o,io,ctx)=>{
 let login=false;const t=[];for(const x of a){if(x==='-'||x==='-l'||x==='--login')login=true;else if(!x.startsWith('-'))t.push(x);}
 const u=t[0]||'root';const U=S.users[u];
 if(!U){o.err(`su: l'utilisateur ${u} n'existe pas ou le compte utilisateur n'est pas disponible`);return 1;}
 if(!isRoot()){const p=ask(ctx,'Mot de passe : ',true);if(U.lock||p!==U.pw||U.pw==='*'||U.pw==='!'){o.err('su: Échec de l\'authentification');return 1;}}
 if(U.shell==='/usr/sbin/nologin'||U.shell==='/bin/false'){o.out('This account is currently not available.');return 1;}
 const env=login?baseEnv(u,U.home,U.uid===0):Object.assign({},cur().env,{USER:u,LOGNAME:u,HOME:U.home,SHELL:U.shell});
 let cwd=cur().cwd;if(login){cwd=get(U.home)?U.home:'/';}
 S.stack.push({user:u,cwd,oldpwd:cwd,env,umask:login?0o022:cur().umask,login,groups:null});
 if(login&&u!=='root')S.stack[S.stack.length-1].umask=0o002;
 if(!login&&U.uid===0)o.out('');
 return 0;});
def('sudo',(a,o,io,ctx)=>{
 if(isRoot())return runCmd(a.filter(x=>x!=='-i'),io,ctx);
 const p=ask(ctx,`[sudo] Mot de passe de ${me()} : `,true);
 if(p!==S.users[me()].pw){o.err('Désolé, essayez de nouveau.\nsudo: 1 tentative de mot de passe incorrecte');return 1;}
 if(!effGroups().includes('sudo')){o.err(`${me()} n'apparaît pas dans le fichier sudoers. Cet incident sera signalé à l'administrateur.`);return 1;}
 S.stack.push({user:'root',cwd:cur().cwd,oldpwd:cur().cwd,env:Object.assign({},cur().env,{USER:'root',HOME:'/root'}),umask:cur().umask,tmp:true});
 try{return runCmd(a,io,ctx);}finally{S.stack.pop();}});
def('exit logout',(a,o,io,ctx,cmdname)=>{
 if(S.stack.length>1){const old=S.stack.pop();if(cmdname==='logout'&&!old.login){}io.events.push({fd:1,s:'exit\n',cls:'hint'});return 0;}
 io.events.push({fd:1,s:'exit\n(simulation) la fenêtre du terminal se fermerait. On relance un nouveau shell.\n',cls:'hint'});return 0;});
def('login',(a,o)=>{o.out('(simulation) utilise plutôt « su - utilisateur » pour changer de compte');return 0;});

/* ---------- exécution d'une commande ---------- */
function runCmd(args,io,ctx,cmd){
 const o=mkIO(io);
 let name=args[0];
 // alias
 if(S.aliases[name]&&!(ctx&&ctx.noAlias)){const al=S.aliases[name];const t=tokenize(al);const ex=[];t.forEach(x=>{if(x.w)ex.push(...expandWord(x.w,ctx));});
  if(ex[0]!==name||true){args=[...ex,...args.slice(1)];name=args[0];}}
 if(args.includes('--help')&&HELPOPT[name]){o.out(HELPOPT[name]);return 0;}
 if(args[1]==='--version'&&CMDS[name]&&!BUILTINS.includes(name)){o.out(`${name} (GNU coreutils) 9.7\nCopyright (C) 2025 Free Software Foundation, Inc.`);return 0;}
 const fn=CMDS[name];
 if(BUILTINS.includes(name)&&fn)return fn(args.slice(1),o,io,ctx,name);
 // externe : recherche
 let target=null;
 if(name.includes('/')){
  const r=lookup(name);
  if(r&&r.denied){o.err(`-bash: ${name}: Permission non accordée`);return 126;}
  if(!r||!r.n){o.err(`-bash: ${name}: Aucun fichier ou dossier de ce type`);return 127;}
  if(r.n.t==='d'){o.err(`-bash: ${name}: est un dossier`);return 126;}
  if(!can(r.n,1)){o.err(`-bash: ${name}: Permission non accordée`);return 126;}
  target=r.n.bin||(r.n.c.startsWith('#!')?'__script':null);
  if(target==='__script'){return runScript(r.n.c,io,ctx);}
  if(!target){o.err(`-bash: ${name}: impossible d'exécuter le fichier binaire : Format d'exécutable incorrect`);return 126;}
 }else{
  const found=pathFind(name,false)[0];
  if(!found){
   if(fn&&!EXT_BIN.includes(name)&&!EXT_SBIN.includes(name)&&!BUILTINS.includes(name)&&['dir','tac','printf','ln','realpath','readlink','logname','chpasswd','ncal','reset','poweroff','halt','htop','most','pico','vim','gedit','nautilus','xdg-open','firefox','mandb','fgrep','login',':','[','source','.','wait','jobs','bg','fg'].includes(name)){return fn(args.slice(1),o,io,ctx,name);}
   if(EXT_SBIN.includes(name)){o.err(`-bash: ${name} : commande introuvable`);io.events.push({fd:2,s:`   ↳ indice : ${name} est dans /usr/sbin, absent du PATH de ${me()}${isRoot()?' (tu as fait « su » sans « - » : le PATH de départ est resté). Tape /usr/sbin/'+name+' ou PATH=/usr/sbin:$PATH ou utilise « su - »':''}.\n`,cls:'hint'});return 127;}
   o.err(`-bash: ${name} : commande introuvable`);return 127;}
  const r=lookup(found);target=r.n.bin||name;
 }
 const impl=CMDS[target];
 if(!impl){o.err(`-bash: ${name} : commande introuvable`);return 127;}
 if(target==='sorties')return impl(args.slice(1),o,io,ctx,target);
 return impl(args.slice(1),o,io,ctx,target);
}
function runScript(src,io,ctx){let code=0;lines(src).forEach(l=>{if(l.startsWith('#'))return;const r=execLine(l,{capture:false,depth:1,noCont:true});r.events.forEach(e=>io.events.push(e));code=S.last;});return code;}

/* ---------- aides textuelles ---------- */
const HELP={
 _:`GNU bash, version 5.2.37(1)-release (x86_64-pc-linux-gnu)
Ces commandes de shell sont définies de manière interne. Saisissez « help » pour voir cette liste.
Tapez « help nom » pour en savoir plus sur la fonction qui s'appelle « nom ».

 alias [-p] [nom[=valeur] ... ]          help [-dms] [motif ...]
 cd [-L|-P] [rép]                         history [-c] [n]
 echo [-neE] [arg ...]                    kill [-s sigspec | -sigspec] pid
 enable [-a] [nom ...]                    pwd [-LP]
 exit [n]                                 read [-p prompt] [nom ...]
 export [-p] [nom[=valeur] ...]           set [-o nom-option] [arg ...]
 printf [-v var] format [arguments]       shopt [-su] [nom-opt ...]
 source fichier                           test [expr]
 type [-afptP] nom [nom ...]              umask [-p] [-S] [mode]
 unalias [-a] nom [nom ...]               unset [-f] [-v] [nom ...]

(Commandes simulées dans ce terminal — tape « aide » pour la liste complète du site.)`,
 cd:`cd: cd [-L|[-P [-e]] [-@]] [rép]
    Change le répertoire de travail du shell.
    Change le répertoire actuel vers REP. Le répertoire REP par défaut est
    la valeur de la variable HOME.
    « cd - » revient au répertoire précédent (OLDPWD).
    « cd .. » remonte au répertoire parent.`,
 echo:`echo: echo [-neE] [arg ...]
    Écrit les arguments sur la sortie standard.
    Affiche les ARGs, séparés par une espace, suivis d'un retour à la ligne.
    Options :
      -n	n'ajoute pas de saut de ligne
      -e	active l'interprétation des barres contre-obliques d'échappement
      -E	supprime explicitement l'interprétation des échappements
    « echo » interprète les caractères suivants (avec -e) :
      \\a alerte (cloche)  \\b retour arrière  \\c supprime la suite
      \\e échappement  \\f saut de page  \\n nouvelle ligne
      \\r retour chariot  \\t tabulation horizontale  \\v tabulation verticale
      \\\\ barre contre-oblique  \\0nnn caractère de code ASCII octal NNN`,
 umask:`umask: umask [-p] [-S] [mode]
    Affiche ou définit le masque de mode de fichier.
    Définit le masque de création de fichiers de l'utilisateur à MODE. Si MODE
    est omis, affiche la valeur actuelle du masque.
    Si MODE commence par un chiffre, il est interprété comme un nombre octal ;
    sinon comme une chaîne de mode symbolique comme celle utilisée par chmod(1).
    Options :
      -p	si MODE est omis, affiche sous une forme réutilisable en entrée
      -S	rend la sortie symbolique ; sinon une valeur octale est affichée`,
 pwd:`pwd: pwd [-LP]
    Affiche le nom du répertoire de travail courant.
      -L	affiche la valeur de $PWD s'il nomme le répertoire de travail courant
      -P	affiche le répertoire physique, sans aucun lien symbolique`,
 type:`type: type [-afptP] nom [nom ...]
    Affiche des informations sur le type de commande.
    Pour chaque NOM, indique comment il serait interprété s'il était utilisé comme
    nom de commande.
    Options :
      -a	affiche tous les emplacements contenant un exécutable nommé NOM ;
    	inclut les alias, les commandes intégrées et les fonctions
      -f	désactive la recherche de fonctions du shell
      -P	force une recherche dans PATH pour chaque NOM
      -p	renvoie le nom du fichier du disque qui serait exécuté
      -t	affiche un seul mot parmi « alias », « keyword », « function », « builtin », « file »`,
 help:`help: help [-dms] [motif ...]
    Affiche des informations sur les commandes intégrées (internes).
      -d	affiche une courte description pour chaque sujet
      -m	affiche l'aide dans un format proche des pages de man(1)
      -s	n'affiche qu'un court résumé d'utilisation pour chaque sujet`,
 history:`history: history [-c] [n]
    Affiche ou manipule la liste d'historique.
      -c	efface la liste d'historique
    !! = commande précédente, !n = commande numéro n, !chaine = dernière commande commençant par chaine`,
 alias:`alias: alias [-p] [nom[=valeur] ... ]
    Définit ou affiche des alias. Ex : alias ll='ls -l'`,
 export:`export: export [-fn] [nom[=valeur] ...] ou export -p
    Définit l'attribut « export » des variables du shell (variables d'environnement transmises aux commandes).`,
 shopt:`shopt: shopt [-pqsu] [-o] [nom-opt ...]
    Active (-s) ou désactive (-u) des options du shell.
    Ex : shopt -s extglob (motifs étendus !(motif) @(a|b) ...), shopt -s failglob, shopt -s dotglob`,
 exit:`exit: exit [n]
    Termine le shell avec le code de retour N. (Après un su, revient au compte précédent.)`,
 kill:`kill: kill [-s sigspec | -n signum | -sigspec] pid | jobspec ... ou kill -l [sigspec]
    Envoie un signal à une tâche. kill -9 PID = SIGKILL (forcé), kill PID = SIGTERM (15).`,
 read:`read: read [-p prompt] [nom ...]
    Lit une ligne depuis l'entrée standard et la découpe en champs.`,
 printf:`printf: printf [-v var] format [arguments]
    Formate et affiche des ARGUMENTS sous le contrôle du FORMAT (%s chaîne, %d entier, \\n retour ligne).`,
 test:`test: test [expr]
    Évalue une expression conditionnelle. -e existe, -f fichier, -d répertoire, -r lisible, -w modifiable, -x exécutable.`,
 unset:`unset: unset [-f] [-v] [nom ...]\n    Supprime des valeurs ou des attributs des variables et des fonctions du shell.`,
 set:`set: set [-abefhkmnptuvxBCHP] [-o nom-option] [--] [arg ...]\n    Sans argument, affiche le nom et la valeur de toutes les variables du shell.`,
 source:`source: source fichier [arguments]\n    Exécute les commandes d'un fichier dans le shell actuel (équivalent : . fichier).`,
 enable:`enable: enable [-a] [-dnps] [-f fichier] [nom ...]\n    Active et désactive les commandes intégrées (internes) du shell. enable -n echo → la commande externe /usr/bin/echo sera utilisée.`
};
const HELPOPT={
 umask:HELP.umask,
 echo:`Utilisation : /usr/bin/echo [OPTION-COURTE]... [CHAÎNE]...
  ou : /usr/bin/echo OPTION-LONGUE
Afficher la ou les CHAÎNEs sur la sortie standard.
  -n             ne pas afficher le caractère de fin de ligne
  -e             permettre l'interprétation des barres obliques inverses
  -E             désactiver l'interprétation des barres obliques inverses (par défaut)
      --help     afficher l'aide et quitter
      --version  afficher des informations de version et quitter
NOTE : votre shell peut avoir sa propre version de echo, qui remplace la
version décrite ici. (C'est le cas de bash : echo est une primitive du shell.)
Pour forcer la version externe : /usr/bin/echo --help`,
 ls:`Utilisation : ls [OPTION]... [FICHIER]...
Afficher des renseignements sur les FICHIERs (du répertoire actuel par défaut).
  -a, --all                  ne pas ignorer les entrées débutant par .
  -A, --almost-all           ne pas inclure . ou .. dans la liste
  -d, --directory            afficher les noms des répertoires, pas leur contenu
  -F, --classify             ajouter un indicateur (*/=>@|) aux entrées
  -h, --human-readable       avec -l, afficher les tailles en format lisible (ex : 1K 234M 2G)
  -i, --inode                afficher le numéro d'index de chaque fichier
  -l                         utiliser un format d'affichage long
  -r, --reverse              inverser l'ordre du tri
  -R, --recursive            afficher récursivement les sous-répertoires
  -S                         trier selon la taille des fichiers, le plus grand d'abord
  -t                         trier selon la date de modification, la plus récente d'abord
  -u                         trier selon la date d'accès
  -U                         ne pas trier ; afficher les entrées dans l'ordre du répertoire
  -1                         afficher un fichier par ligne
      --color[=QUAND]        colorer la sortie ; QUAND peut être 'always', 'auto' ou 'never'`,
 mkdir:`Utilisation : mkdir [OPTION]... RÉPERTOIRE...
Créer les RÉPERTOIREs s'ils n'existent pas.
  -m, --mode=MODE   définir les permissions (comme avec chmod), au lieu de a=rwx - umask
  -p, --parents     ne pas renvoyer d'erreur s'il existe, créer les répertoires parents
  -v, --verbose     afficher un message pour chaque répertoire créé`,
 rm:`Utilisation : rm [OPTION]... [FICHIER]...
Supprimer (unlink) les FICHIERs.
  -f, --force           ignorer les fichiers inexistants, ne jamais demander
  -i                    demander avant chaque suppression
  -r, -R, --recursive   supprimer les répertoires et leur contenu récursivement
  -d, --dir             supprimer les répertoires vides
  -v, --verbose         expliquer ce qui est fait`,
 cp:`Utilisation : cp [OPTION]... SOURCE DEST
  ou : cp [OPTION]... SOURCE... RÉPERTOIRE
  -a, --archive        identique à -dR --preserve=all
  -d                   copier les liens symboliques eux-mêmes
  -f, --force          si un fichier de destination ne peut être ouvert, le supprimer et réessayer
  -i, --interactive    demander confirmation avant d'écraser
  -p                   préserver le mode, la propriété et les horodatages
  -R, -r, --recursive  copier récursivement les répertoires
  -v, --verbose        expliquer ce qui est fait`,
 mv:`Utilisation : mv [OPTION]... SOURCE DEST
  ou : mv [OPTION]... SOURCE... RÉPERTOIRE
Renommer SOURCE en DEST, ou déplacer les SOURCEs vers RÉPERTOIRE.
  -f, --force          ne pas demander de confirmation avant d'écraser
  -i, --interactive    demander confirmation avant d'écraser
  -v, --verbose        expliquer ce qui est fait`,
 chmod:`Utilisation : chmod [OPTION]... MODE[,MODE]... FICHIER...
  ou : chmod [OPTION]... MODE-OCTAL FICHIER...
Modifier le mode de chaque FICHIER en MODE.
  -c, --changes   comme --verbose mais seulement en cas de modification
  -v, --verbose   afficher un diagnostic pour chaque fichier traité
  -R, --recursive modifier récursivement fichiers et répertoires
Chaque MODE est de la forme « [ugoa]*([-+=]([rwxXst]*|[ugo]))+|[-+=][0-7]+ ».`,
 cat:`Utilisation : cat [OPTION]... [FICHIER]...
Concaténer les FICHIERs vers la sortie standard.
Sans FICHIER ou quand FICHIER est -, lire l'entrée standard.
  -A, --show-all           équivalent à -vET
  -b, --number-nonblank    numéroter les lignes non vides
  -E, --show-ends          afficher $ à la fin de chaque ligne
  -n, --number             numéroter toutes les lignes en sortie
  -s, --squeeze-blank      supprimer les lignes vides répétées
  -T, --show-tabs          afficher les caractères TAB comme ^I
  -v, --show-nonprinting   utiliser les notations ^ et M- (sauf LFD et TAB)`,
 wc:`Utilisation : wc [OPTION]... [FICHIER]...
Afficher le nombre de sauts de ligne, de mots et d'octets pour chaque FICHIER,
ainsi qu'une ligne totale si plus d'un FICHIER est indiqué.
  -c, --bytes            afficher le nombre d'octets
  -m, --chars            afficher le nombre de caractères
  -l, --lines            afficher le nombre de sauts de lignes
  -L, --max-line-length  afficher la largeur maximale d'affichage
  -w, --words            afficher le nombre de mots`,
 head:`Utilisation : head [OPTION]... [FICHIER]...
Afficher les 10 premières lignes de chaque FICHIER.
  -c, --bytes=[-]NUM   afficher les NUM premiers octets ; avec - : tout sauf les NUM derniers
  -n, --lines=[-]NUM   afficher les NUM premières lignes ; avec - : tout sauf les NUM dernières
  -q, --quiet          ne jamais afficher d'en-tête donnant les noms de fichiers
  -v, --verbose        toujours afficher les en-têtes`,
 tail:`Utilisation : tail [OPTION]... [FICHIER]...
Afficher les 10 dernières lignes de chaque FICHIER.
  -c, --bytes=[+]NUM  afficher les NUM derniers octets ; +NUM : à partir de l'octet NUM
  -f, --follow        afficher les données ajoutées au fur et à mesure
  -n, --lines=[+]NUM  afficher les NUM dernières lignes ; +NUM : à partir de la ligne NUM
  -q, --quiet         ne jamais afficher d'en-tête`,
 cut:`Utilisation : cut OPTION... [FICHIER]...
Afficher des parties sélectionnées des lignes de chaque FICHIER.
  -b, --bytes=LISTE       ne sélectionner que ces octets
  -c, --characters=LISTE  ne sélectionner que ces caractères
  -d, --delimiter=DÉLIM   utiliser DÉLIM au lieu de la tabulation comme séparateur de champs
  -f, --fields=LISTE      ne sélectionner que ces champs
  -s, --only-delimited    ne pas afficher les lignes sans délimiteur
      --output-delimiter=CHAÎNE  utiliser CHAÎNE comme délimiteur de sortie
LISTE : N, N-, N-M ou -M, séparés par des virgules (ex : 1,3 ou 5-9).`,
 tr:`Utilisation : tr [OPTION]... ENS1 [ENS2]
Convertir, compresser et/ou supprimer des caractères lus sur l'entrée standard.
  -c, --complement   utiliser le complément de ENS1
  -d, --delete       supprimer les caractères de ENS1
  -s, --squeeze-repeats  remplacer chaque séquence d'un caractère répété par une seule occurrence
Ex : tr 'a-z' 'A-Z'  |  tr -s ' '  |  tr ':' '\\n'  |  tr -d '0-9'`,
 sort:`Utilisation : sort [OPTION]... [FICHIER]...
Afficher la concaténation triée de tous les FICHIERs.
  -f   ignorer la casse     -n   trier numériquement     -r   inverser
  -u   n'afficher que la première d'une série de lignes égales
  -t SEP   utiliser SEP comme séparateur de champs    -k N   trier selon le champ N
  -o FICHIER   écrire le résultat dans FICHIER`,
 uniq:`Utilisation : uniq [OPTION]... [ENTRÉE [SORTIE]]
Filtrer les lignes identiques ADJACENTES (à utiliser après sort).
  -c   préfixer les lignes par le nombre d'occurrences
  -d   n'afficher que les lignes dupliquées
  -u   n'afficher que les lignes uniques
  -i   ignorer la casse`,
 grep:`Utilisation : grep [OPTION]... MOTIFS [FICHIER]...
Chercher les MOTIFS dans chaque FICHIER.
  -E   MOTIFS sont des expressions rationnelles étendues
  -F   MOTIFS sont des chaînes     -i   ignorer la casse
  -v   sélectionner les lignes sans correspondance
  -w   correspondance de mots entiers   -x   lignes entières
  -c   n'afficher que le nombre de lignes correspondantes
  -n   afficher le numéro de ligne   -l   n'afficher que les noms des fichiers
  -o   n'afficher que la partie correspondante   -r   récursif`,
 du:`Utilisation : du [OPTION]... [FICHIER]...
Afficher l'espace disque utilisé par chaque FICHIER, récursivement pour les répertoires.
  -a, --all             afficher aussi les fichiers, pas seulement les répertoires
      --apparent-size   afficher la taille apparente plutôt que l'occupation disque
  -b, --bytes           équivalent à --apparent-size --block-size=1 (taille en octets)
  -c, --total           produire un total général
  -h, --human-readable  afficher les tailles dans un format lisible (ex : 1K 234M 2G)
  -k                    comme --block-size=1K
  -s, --summarize       n'afficher qu'un total pour chaque argument`,
 df:`Utilisation : df [OPTION]... [FICHIER]...
Afficher des informations sur le système de fichiers contenant chaque FICHIER.
  -h, --human-readable  afficher les tailles en puissances de 1024 (ex : 1023M)
  -H, --si              afficher les tailles en puissances de 1000 (ex : 1.1G)
  -T, --print-type      afficher le type de système de fichiers`,
 adduser:`adduser [--home REP] [--shell SHELL] [--no-create-home] [--uid ID]
[--gid ID | --ingroup GROUPE] [--disabled-password] UTILISATEUR
   Ajoute un utilisateur normal
adduser --system [...] UTILISATEUR      Ajoute un utilisateur système
adduser --group GROUPE / addgroup GROUPE  Ajoute un groupe
adduser UTILISATEUR GROUPE              Ajoute un utilisateur existant à un groupe existant`,
 useradd:`Utilisation : useradd [options] IDENTIFIANT
       useradd -D
  -b, --base-dir REP_BASE       répertoire de base pour le répertoire personnel
  -c, --comment COMMENTAIRE     champ GECOS
  -d, --home-dir REP_PERSO      répertoire personnel
  -D, --defaults                afficher ou modifier la configuration par défaut
  -g, --gid GROUPE              groupe primaire
  -G, --groups GROUPES          liste des groupes supplémentaires
  -m, --create-home             créer le répertoire personnel (copie de /etc/skel)
  -s, --shell INTERPRÉTEUR      interpréteur de connexion
  -u, --uid UID                 identifiant de l'utilisateur`,
 passwd:`Utilisation : passwd [options] [IDENTIFIANT]
  -d, --delete       supprimer le mot de passe du compte
  -l, --lock         verrouiller le compte (ajoute ! devant le hachage dans /etc/shadow)
  -u, --unlock       déverrouiller le compte
  -S, --status       afficher l'état du mot de passe (P, L, NP)`
};
const MAN={
 ls:{d:'Afficher le contenu de répertoires',syn:'ls [OPTION]... [FICHIER]...',o:[['-a, --all','ne pas ignorer les entrées débutant par .'],['-A','comme -a mais sans . ni ..'],['-d','afficher les répertoires eux-mêmes et non leur contenu'],['-l','format long (type, droits, liens, propriétaire, groupe, taille, date, nom)'],['-h','tailles lisibles (avec -l)'],['-R','récursif'],['-S','trier par taille décroissante'],['-t','trier par date de modification (plus récent en premier)'],['-r','inverser le tri'],['-i','numéro d\'inode'],['-F','ajoute / * @ selon le type']]},
 cd:{d:'commande interne de bash : changer de répertoire (voir help cd)',s:1},
 pwd:{d:'Afficher le nom du répertoire de travail',o:[['-L','logique'],['-P','physique (liens résolus)']]},
 mkdir:{d:'Créer des répertoires',syn:'mkdir [OPTION]... RÉPERTOIRE...',o:[['-p, --parents','créer les répertoires parents si nécessaire, pas d\'erreur s\'ils existent'],['-m, --mode=MODE','fixer les droits à la création'],['-v','verbeux']]},
 rmdir:{d:'Supprimer des répertoires vides',o:[['-p','supprimer aussi les répertoires parents s\'ils deviennent vides'],['-v','verbeux']]},
 rm:{d:'Effacer des fichiers ou des répertoires',o:[['-i','demander confirmation'],['-r, -R','récursif (répertoire et contenu)'],['-f','forcer, ne rien demander'],['-v','verbeux']]},
 cp:{d:'Copier des fichiers et des répertoires',syn:'cp [OPTION]... SOURCE... DESTINATION',o:[['-r','copier récursivement'],['-i','confirmer avant d\'écraser'],['-p','préserver droits, propriétaire, dates'],['-a','archive = -dR --preserve=all'],['-f','forcer'],['-v','verbeux']],x:'La copie appartient à celui qui copie ; ses droits = droits de la source moins le umask. Si la destination existe, seul son contenu change (elle garde propriétaire et droits).'},
 mv:{d:'Déplacer ou renommer des fichiers',o:[['-i','confirmer avant d\'écraser'],['-f','ne pas confirmer'],['-v','verbeux']],x:'Il faut le droit w+x sur le répertoire source et le répertoire destination. Aucun droit sur le fichier lui-même (même partition).'},
 touch:{d:'Modifier l\'horodatage d\'un fichier (crée un fichier vide s\'il n\'existe pas)'},
 cat:{d:'Concaténer des fichiers et les afficher sur la sortie standard',o:[['-n','numéroter toutes les lignes'],['-b','numéroter les lignes non vides'],['-E','afficher $ en fin de ligne'],['-v','afficher les caractères non imprimables'],['-A','= -vET']]},
 less:{d:'Pagineur : afficher un fichier page par page',o:[['Espace','page suivante'],['b','page précédente'],['Entrée','ligne suivante'],['g / G','début / fin'],[':n / :p','fichier suivant / précédent'],['/motif','chercher en avant'],['?motif','chercher en arrière'],['q','quitter']]},
 more:{d:'Pagineur plus ancien et plus limité que less'},
 head:{d:'Afficher le début des fichiers',o:[['-n N','N premières lignes (10 par défaut)'],['-n -N','tout sauf les N dernières lignes'],['-c N','N premiers octets'],['-q','sans en-tête']]},
 tail:{d:'Afficher la dernière partie de fichiers',o:[['-n N','N dernières lignes'],['-n +N','à partir de la ligne N'],['-f','suivre le fichier en continu (journaux)'],['-q','sans en-tête']]},
 wc:{d:'Compter les lignes, mots et octets',o:[['-l','lignes'],['-w','mots'],['-c','octets'],['-m','caractères'],['-L','longueur de la plus longue ligne']],x:'Sans argument, wc lit l\'entrée standard et n\'affiche pas de nom de fichier : wc -l < fic ou cat fic | wc -l.'},
 cut:{d:'Supprimer une partie de chaque ligne d\'un fichier (extraire colonnes)',o:[['-d C','délimiteur de champs (tabulation par défaut)'],['-f LISTE','champs à garder (1,3 ou 2-4)'],['-c LISTE','caractères à garder'],['--output-delimiter=S','séparateur en sortie']]},
 tr:{d:'Convertir ou éliminer des caractères (lit uniquement l\'entrée standard)',o:[['-s','compresser les répétitions'],['-d','supprimer'],['-c','complément']]},
 sort:{d:'Trier les lignes de fichiers texte',o:[['-n','numérique'],['-r','inverse'],['-u','uniques'],['-t C -k N','trier sur le champ N avec le séparateur C'],['-f','ignorer la casse']]},
 uniq:{d:'Signaler ou supprimer les lignes répétées (adjacentes)',o:[['-c','compter'],['-d','seulement les doublons'],['-u','seulement les uniques']]},
 grep:{d:'Afficher les lignes correspondant à un motif',o:[['-i','ignorer la casse'],['-v','inverser'],['-n','numéros de ligne'],['-c','compter'],['-E','regex étendues'],['-w','mot entier'],['-r','récursif'],['-l','noms de fichiers']]},
 chmod:{d:'Modifier les bits des droits d\'accès d\'un fichier',syn:'chmod [OPTION]... MODE FICHIER...',o:[['-R','récursif'],['-v','verbeux'],['mode octal','ex. 754 = rwxr-xr--, 4755 = setuid'],['mode symbolique','[ugoa][+-=][rwxXst] ex. u+x,g-w,o=r']],x:'X (majuscule) : exécution seulement pour les répertoires et fichiers déjà exécutables. s = setuid/setgid, t = sticky bit.'},
 chown:{d:'Modifier le propriétaire et le groupe d\'un fichier',syn:'chown [OPTION]... [PROPRIÉTAIRE][:[GROUPE]] FICHIER...',o:[['-R','récursif'],['toto:audio','propriétaire toto, groupe audio'],[':audio','seulement le groupe'],['toto:','propriétaire toto et son groupe de connexion']]},
 chgrp:{d:'Modifier le groupe propriétaire',o:[['-R','récursif']]},
 umask:{d:'commande interne de bash : masque de création de fichiers (voir help umask)'},
 echo:{d:'Afficher une ligne de texte',o:[['-n','pas de retour à la ligne'],['-e','interpréter \\n \\t ...'],['-E','ne pas interpréter (défaut)'],['--help','aide (version externe /usr/bin/echo seulement)']],x:'bash possède sa propre version interne de echo, prioritaire.'},
 man:{d:'Interface de consultation des manuels de référence en ligne',syn:'man [section] page',o:[['1','commandes utilisateur'],['2','appels système'],['3','fonctions de bibliothèques'],['4','fichiers spéciaux (/dev)'],['5','formats de fichiers (/etc/passwd)'],['6','jeux'],['7','divers'],['8','commandes d\'administration'],['-k mot','= apropos'],['-f mot','= whatis']],x:'Navigation : Espace, b, Entrée, g, G, /mot, q.'},
 help:{d:'commande interne : aide sur les commandes internes de bash'},
 type:{d:'commande interne : nature d\'une commande (alias, mot-clé, fonction, primitive, fichier)'},
 which:{d:'Localiser une commande (externe) dans le PATH',o:[['-a','toutes les correspondances']]},
 whereis:{d:'Rechercher les fichiers exécutables, les sources et les pages de manuel d\'une commande',o:[['-b','exécutables'],['-m','manuels'],['-s','sources']]},
 whatis:{d:'Afficher la description d\'une ligne des pages de manuel'},
 apropos:{d:'Chercher le nom et la description des pages de manuel'},
 du:{d:'Estimer l\'espace occupé par des fichiers',o:[['-s','total seulement'],['-h','lisible'],['-a','tous les fichiers'],['-b','taille en octets'],['-k','en Kio'],['-c','total général']]},
 df:{d:'Indiquer l\'espace occupé par les systèmes de fichiers',o:[['-h','lisible (1024)'],['-H','lisible (1000)'],['-T','type']]},
 mount:{d:'Monter un système de fichiers',syn:'mount [périphérique] [point_de_montage]'},
 umount:{d:'Démonter des systèmes de fichiers'},
 fdisk:{d:'Manipuler la table de partitions d\'un disque',s:8,o:[['-l','lister les partitions']]},
 file:{d:'Déterminer le type d\'un fichier'},
 stat:{d:'Afficher l\'état d\'un fichier (droits octaux, inode, dates)'},
 ln:{d:'Créer des liens entre fichiers',o:[['-s','lien symbolique (raccourci)'],['(sans option)','lien physique (même inode)']]},
 find:{d:'Rechercher des fichiers dans une hiérarchie de répertoires',syn:'find [chemin] [-name motif] [-type f|d] [-user nom]'},
 tty:{d:'Afficher le nom de fichier du terminal associé à l\'entrée standard'},
 mesg:{d:'Contrôler l\'accès en écriture à votre terminal',syn:'mesg [y|n]'},
 write:{d:'Envoyer un message à un autre utilisateur',syn:'write utilisateur [tty]'},
 wall:{d:'Écrire un message sur tous les terminaux'},
 su:{d:'Exécuter une commande avec un autre identifiant d\'utilisateur et de groupe',syn:'su [options] [-] [utilisateur]',o:[['-, -l, --login','démarrer un shell de connexion (environnement complet de la cible, PATH de root avec /usr/sbin)'],['(sans -)','garde l\'environnement courant (PATH sans /usr/sbin !)']]},
 sudo:{d:'Exécuter une commande en tant qu\'un autre utilisateur (il faut être dans le groupe sudo)',s:8},
 passwd:{d:'Modifier le mot de passe d\'un utilisateur',o:[['-l','verrouiller'],['-u','déverrouiller'],['-d','supprimer le mot de passe'],['-S','état']]},
 adduser:{d:'Ajouter un utilisateur ou un groupe au système (script Debian de haut niveau)',s:8,o:[['--home REP','répertoire personnel'],['--shell SHELL','interpréteur'],['--system','compte système'],['--ingroup GRP','groupe primaire'],['adduser user groupe','ajouter un utilisateur existant à un groupe']],x:'Configuration : /etc/adduser.conf. Copie /etc/skel dans le répertoire personnel.'},
 useradd:{d:'Créer un nouvel utilisateur (commande de bas niveau)',s:8,o:[['-m','créer le répertoire personnel'],['-s SHELL','interpréteur'],['-b BASE','répertoire de base'],['-d REP','répertoire personnel'],['-D','valeurs par défaut'],['-G g1,g2','groupes secondaires']],x:'Configuration : /etc/default/useradd. Sans option : pas de répertoire, pas de mot de passe, shell /bin/sh.'},
 deluser:{d:'Supprimer un utilisateur ou un groupe du système',s:8,o:[['--remove-home','supprimer le répertoire personnel'],['--remove-all-files','supprimer tous les fichiers de l\'utilisateur'],['deluser user groupe','retirer user du groupe']]},
 userdel:{d:'Supprimer un compte utilisateur',s:8,o:[['-r','supprimer le répertoire personnel']]},
 addgroup:{d:'Ajouter un groupe',s:8,o:[['--system','groupe système']]},
 groupadd:{d:'Créer un nouveau groupe',s:8},
 delgroup:{d:'Supprimer un groupe',s:8},groupdel:{d:'Supprimer un groupe',s:8},
 usermod:{d:'Modifier un compte utilisateur',s:8,o:[['-aG groupe','ajouter à un groupe secondaire (-a indispensable sinon remplace)'],['-s','shell'],['-L / -U','verrouiller / déverrouiller']]},
 grpck:{d:'Vérifier l\'intégrité des fichiers de groupes (/etc/group)',s:8},
 chsh:{d:'Changer l\'interpréteur de commandes de connexion',o:[['-s SHELL','nouveau shell']]},
 chfn:{d:'Modifier le nom complet et les informations (champ GECOS, n°5 de /etc/passwd)'},
 id:{d:'Afficher les identifiants d\'utilisateur et de groupe (uid, gid, groupes)',o:[['-u','uid'],['-g','gid'],['-G','tous les groupes'],['-n','noms au lieu des numéros']]},
 groups:{d:'Afficher les groupes auxquels appartient un utilisateur'},
 who:{d:'Afficher les utilisateurs connectés'},whoami:{d:'Afficher l\'identifiant de l\'utilisateur effectif'},
 passwd5:{d:'fichier des mots de passe',s:5},
 nano:{d:'Petit éditeur de texte en console (^O enregistrer, ^X quitter, ^G aide, ^W chercher, ^K couper, ^U coller)'},
 date:{d:'Afficher ou configurer la date et l\'heure'},cal:{d:'Afficher un calendrier'},
 uname:{d:'Afficher des informations sur le système',o:[['-a','tout'],['-r','version du noyau'],['-n','nom de la machine']]},
 hostname:{d:'Afficher ou définir le nom d\'hôte'},
 ps:{d:'Afficher l\'état des processus',o:[['-ef / aux','tous les processus']]},
 kill:{d:'Envoyer un signal à un processus',s:1,o:[['-9','SIGKILL'],['-15','SIGTERM (défaut)'],['-l','liste des signaux']]},
 tee:{d:'Lire l\'entrée standard et écrire à la fois sur la sortie standard et dans des fichiers',o:[['-a','ajouter au lieu d\'écraser']]},
 seq:{d:'Afficher une séquence de nombres'},nl:{d:'Numéroter les lignes d\'un fichier'},tac:{d:'Concaténer et afficher des fichiers à l\'envers'},rev:{d:'Inverser les caractères de chaque ligne'},
 sed:{d:'Éditeur de flux pour filtrer et transformer du texte',o:[['s/a/b/','remplacer la première occurrence'],['s/a/b/g','toutes les occurrences'],['Nd','supprimer la ligne N'],['-n Np','afficher seulement la ligne N']]},
 awk:{d:'Langage de traitement de motifs (colonnes)',o:[["awk -F: '{print $1}'",'premier champ']]},
 diff:{d:'Comparer des fichiers ligne à ligne'},cmp:{d:'Comparer deux fichiers octet par octet'},
 env:{d:'Afficher les variables d\'environnement'},printenv:{d:'Afficher tout ou partie de l\'environnement'},
 apt:{d:'Interface en ligne de commande pour la gestion des paquets',s:8,o:[['update','recharger la liste des paquets'],['upgrade','mettre à jour'],['install p1 p2','installer'],['remove','enlever']]},
 ip:{d:'Afficher et manipuler le routage, les interfaces réseau',s:8,o:[['ip a','adresses'],['ip r','routes']]},
 ping:{d:'Envoyer des paquets ICMP ECHO_REQUEST',o:[['-c N','N paquets']]},
 lsblk:{d:'Afficher les périphériques de type bloc'},free:{d:'Afficher la quantité de mémoire libre et utilisée'},
 bash:{d:'Interpréteur de commandes GNU Bourne-Again SHell',x:'Ordre des expansions : accolades, tilde, paramètres/variables, substitution de commandes, arithmétique, découpage en mots, chemins (motifs).'},
 hier:{d:'Description de la hiérarchie du système de fichiers',s:7,x:'/ racine, /bin commandes, /boot noyau, /dev périphériques, /etc configuration, /home utilisateurs, /lib bibliothèques, /media amovibles, /mnt montages temporaires, /opt applications tierces, /proc processus (virtuel), /root admin, /sbin admin, /srv services, /sys (virtuel), /tmp temporaire, /usr hiérarchie secondaire, /var données variables (journaux /var/log)'},
 test:{d:'Vérifier le type d\'un fichier et comparer des valeurs'},
 basename:{d:'Éliminer le chemin d\'accès et le suffixe d\'un nom de fichier'},dirname:{d:'Supprimer le dernier composant d\'un nom de fichier'},
 xargs:{d:'Construire et exécuter des lignes de commandes à partir de l\'entrée standard'},
 shutdown:{d:'Arrêter ou redémarrer la machine',s:8}
};

/* ---------- API ---------- */
function init(saved){S=saved||freshState();}
function prompt(){
 const c=cur();const h=c.env.HOME;let p=c.cwd;
 if(p===h)p='~';else if(h!=='/'&&p.startsWith(h+'/'))p='~'+p.slice(h.length);
 return {user:me(),host:'debian13-lycee',path:p,sym:isRoot()?'#':'$',root:isRoot()};
}
// run : renvoie {events, ask?:{prompt,secret,stream,delim}, echoLine?}
function run(line,state){
 state=state||{};
 let hist;
 try{hist=preHistory(line);}catch(e){return {events:[{fd:2,s:e.err+'\n'}]};}
 const l=hist.line;
 const snap=structuredCloneSafe(S);
 const aiRef={i:0};
 try{
  const opts={answers:state.answers||[],aiRef,ttyIn:state.ttyIn,noCont:true};
  // heredoc : on prépare le contenu si fourni
  const r=execLineWithHeredoc(l,opts,state.heredoc);
  if(!state.noHist&&l.trim()){S.history.push(l);}
  return {events:r.events,echo:hist.changed?l:null};
 }catch(e){
  if(e instanceof NeedAsk){S=snap;return {ask:{prompt:e.prompt,secret:e.secret,stream:e.stream},line:l,echo:hist.changed?l:null};}
  if(e&&e.heredocNeed){S=snap;return {ask:{prompt:'> ',heredoc:e.delim},line:l};}
  S=snap;if(typeof console!=='undefined')console.error(e);return {events:[{fd:2,s:'(erreur interne du simulateur : '+(e&&e.message||e)+')\n'}]};
 }
}
function execLineWithHeredoc(l,opts,heredoc){
 if(/<<\s*\S/.test(l)&&heredoc===undefined){const m=l.match(/<<\s*['"]?([^'"\s;|&<>]+)/);throw {heredocNeed:true,delim:m[1]};}
 const res={events:[]};
 const toks=tokenize(l);const list=parse(toks);
 const ctx={answers:opts.answers,ai:opts.aiRef,depth:0,ttyIn:opts.ttyIn,heredoc:heredoc!==undefined?heredoc:undefined};
 let skip=false;
 for(const item of list){if(!skip){S.last=runPipe(item.pipe,ctx,res,{});}if(item.op==='&&')skip=S.last!==0;else if(item.op==='||')skip=S.last===0;else skip=false;}
 return res;
}
function structuredCloneSafe(o){return typeof structuredClone==='function'?structuredClone(o):JSON.parse(JSON.stringify(o));}
function saveFile(path,text){
 const n=get(path);
 if(n){if(!can(n,2))return {err:`[ Erreur d'écriture de ${path} : Permission non accordée ]`};n.c=text;n.mt=Date.now();return {ok:lines(text).length};}
 const pr=parentOf(path);const par=get(pr.dir);
 if(!par)return {err:`[ Erreur d'écriture de ${path} : Aucun fichier ou dossier de ce type ]`};
 if(!can(par,2)||!can(par,1))return {err:`[ Erreur d'écriture de ${path} : Permission non accordée ]`};
 par.ch[pr.name]=F(0o666&~cur().umask,me(),primaryGroup(par),text);par.ch[pr.name].mt=Date.now();return {ok:lines(text).length};
}
function complete(word,isFirst){
 // complétion : commandes si 1er mot, sinon chemins
 if(isFirst&&!word.includes('/')){
  const all=new Set([...BUILTINS,...Object.keys(S.aliases)]);
  (cur().env.PATH||'').split(':').forEach(d=>{const n=get(d);if(n&&n.t==='d')Object.keys(n.ch).forEach(k=>all.add(k));});
  return [...all].filter(x=>x.startsWith(word)).sort();
 }
 let w=word,pre='';
 if(w.startsWith('~')){const i=w.indexOf('/');const nm=i<0?w.slice(1):w.slice(1,i);if(i<0)return Object.keys(S.users).filter(u=>u.startsWith(nm)).map(u=>'~'+u+'/');pre=w.slice(0,i+1);w=(S.users[nm]?S.users[nm].home:cur().env.HOME)+w.slice(i);}
 const i=w.lastIndexOf('/');const dir=i<0?'.':(w.slice(0,i)||'/');const base=w.slice(i+1);
 const n=get(dir);if(!n||n.t!=='d'||!can(n,4))return [];
 return Object.keys(n.ch).filter(k=>k.startsWith(base)&&(base.startsWith('.')||!k.startsWith('.'))).sort().map(k=>{const full=(i<0?'':word.slice(0,word.lastIndexOf('/')+1))+k;const c=n.ch[k];const isD=c.t==='d'||(c.t==='l'&&get(dir+'/'+k)&&get(dir+'/'+k).t==='d');return full.replace(/ /g,'\\ ')+(isD?'/':'');});
}
return {init,run,prompt,saveFile,complete,state:()=>S,cmds:()=>Object.keys(CMDS),MAN,HELPOPT};
})();
if(typeof module!=='undefined')module.exports=SH;
