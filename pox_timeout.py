"""
Flow Rule Timeout Manager - POX Controller
Based on: SDN MINI PROJECT REPORT (Anwesha Manik)
"""

from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

class TimeoutSwitch(object):
    def __init__(self, connection):
        self.connection = connection
        # Dictionary to map MAC addresses to switch ports
        self.mac_to_port = {}
        connection.addListeners(self)

    def _handle_PacketIn(self, event):
        packet = event.parsed
        if not packet.parsed: return
        
        # Ignore LLDP packets
        if packet.type == packet.LLDP_TYPE or packet.dst.isBridgeFiltered():
            return

        # Learn the source MAC address and port
        self.mac_to_port[packet.src] = event.port

        # If we know the destination port, install a flow rule
        if packet.dst in self.mac_to_port:
            out_port = self.mac_to_port[packet.dst]
            
            log.info(f"Installing flow: {packet.src} -> {packet.dst} on port {out_port}")
            
            msg = of.ofp_flow_mod()
            msg.match = of.ofp_match.from_packet(packet, event.port)
            # Apply timeouts as specified in the report
            msg.idle_timeout = 10
            msg.hard_timeout = 10
            msg.actions.append(of.ofp_action_output(port=out_port))
            msg.buffer_id = event.ofp.buffer_id
            self.connection.send(msg)
            
        else:
            # If destination is unknown, flood the packet
            msg = of.ofp_packet_out()
            msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
            msg.data = event.ofp
            msg.in_port = event.port
            self.connection.send(msg)

def launch():
    """Starts the component"""
    def start_switch(event):
        log.info(f"Controlling Switch: {event.connection}")
        TimeoutSwitch(event.connection)
    
    core.openflow.addListenerByName("ConnectionUp", start_switch)
    log.info("TimeoutSwitch component running.")
