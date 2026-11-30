// src/lwipopts.h
#ifndef _LWIPOPTS_H
#define _LWIPOPTS_H

// Core lock configuration for thread-safe background architecture
#define NO_SYS                      0
#define LWIP_SOCKET                 0
#define LWIP_NETCONN                0
#define SYS_LIGHTWEIGHT_PROT        1

#define ETHARP_SUPPORT_VLAN         0
#define LWIP_NETIF_STATUS_CALLBACK  1
#define LWIP_NETIF_LINK_CALLBACK    1

#define TCP_MSS                     1460
#define TCP_WND                     (8 * TCP_MSS)
#define TCP_SND_BUF                 (8 * TCP_MSS)

#define MEM_LIBC_MALLOC             0
#define LWIP_DISABLE_TCP_SANITY_CHECKS   1
#endif
