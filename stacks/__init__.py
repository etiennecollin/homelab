from config.stacks import *
from deploy.utils.stacks import Stack

from .actual_budget import ACTUAL_BUDGET
from .authelia import AUTHELIA
from .copyparty import COPYPARTY
from .ddclient import DDCLIENT
from .diun import DIUN
from .dockge import DOCKGE
from .gatus import GATUS
from .homepage import HOMEPAGE
from .immich import IMMICH
from .nextcloud import NEXTCLOUD
from .ntfy import NTFY
from .nut import NUT
from .paperless import PAPERLESS
from .peanut import PEANUT
from .peanut_monitor import PEANUT_MONITOR
from .pihole import PIHOLE
from .redbot import REDBOT
from .stirling_pdf import STIRLING_PDF
from .strata import STRATA
from .traefik import TRAEFIK
from .unifi_voucher_manager import UNIFI_VOUCHER_MANAGER
from .vaultwarden import VAULTWARDEN

actual_budget = Stack(ACTUAL_BUDGET)
authelia = Stack(AUTHELIA, authelia_config)
copyparty = Stack(COPYPARTY, copyparty_config)
ddclient = Stack(DDCLIENT)
diun = Stack(DIUN, diun_config)
dockge = Stack(DOCKGE, dockge_config)
gatus = Stack(GATUS, gatus_config)
homepage = Stack(HOMEPAGE)
immich = Stack(IMMICH, immich_config)
nextcloud = Stack(NEXTCLOUD, nextcloud_config)
ntfy = Stack(NTFY)
nut = Stack(NUT, nut_config)
paperless = Stack(PAPERLESS, paperless_config)
peanut = Stack(PEANUT, peanut_config)
peanut_monitor = Stack(PEANUT_MONITOR, peanut_monitor_config)
pihole = Stack(PIHOLE, pihole_config)
redbot = Stack(REDBOT, redbot_config)
stirling_pdf = Stack(STIRLING_PDF)
strata = Stack(STRATA, strata_config)
traefik = Stack(TRAEFIK, traefik_config)
unifi_voucher_manager = Stack(UNIFI_VOUCHER_MANAGER, unifi_voucher_manager_config)
vaultwarden = Stack(VAULTWARDEN, vaultwarden_config)
