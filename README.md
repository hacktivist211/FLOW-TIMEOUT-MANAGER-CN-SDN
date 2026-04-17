# FLOW-TIMEOUT-MANAGER-CN-SDN


## Project Overview
This project implements a **Flow Rule Timeout Manager** using the **POX SDN Controller**. It demonstrates the dynamic management of flow rules in an OpenFlow-enabled network by applying **Idle Timeouts** and **Hard Timeouts**. 

The primary goal is to prevent flow table exhaustion and ensure network security by automatically removing stale or unused entries from the switches.

## Features
- **L2 Learning Switch**: Automatically learns MAC addresses and maps them to switch ports.
- **Timeout Enforcement**:
  - **Idle Timeout (10s)**: Removes flow rules after 10 seconds of inactivity.
  - **Hard Timeout (10s)**: Forcefully removes flow rules after 10 seconds, regardless of traffic.
- **Centralized Control**: Manages flow tables across multiple switches from a single POX controller.
- **Traffic Monitoring**: Real-time logging of flow installations in the controller console.

## Network Topology
The project uses a standard Mininet topology:
- **1 OpenFlow Switch (s1)**
- **3 Hosts (h1, h2, h3)**
- **1 Remote Controller (POX)**

## Installation & Setup

### 1. Prerequisites
- **Parrot Security OS** (or any Debian-based Linux)
- **Mininet**: `sudo apt install mininet`
- **POX Controller**: 
  ```bash
  git clone [http://github.com/noxrepo/pox](http://github.com/noxrepo/pox)
  cd pox
  ```

### 2. Configuration
Place the `pox_timeout.py` script into the `pox/pox/` directory:
```bash
cp path/to/pox_timeout.py ~/pox/pox/
```

## How to Run

### Step 1: Start the POX Controller
In the first terminal:
```bash
cd ~/pox
python3 ./pox.py pox_timeout
```

### Step 2: Start the Mininet Topology
In a second terminal:
```bash
sudo mn --topo single,3 --controller remote
```

### Step 3: Generate Traffic
In the Mininet CLI:
```bash
mininet> h1 ping -c 4 h2
mininet> h2 ping -c 4 h3
```

### Step 4: Verify Flow Rules
To see the active flows and their timeout settings:
```bash
mininet> dpctl dump-flows
```

## Performance Evaluation
The system is evaluated based on:
1. **Connectivity**: Successful pings between all hosts.
2. **Rule Expiry**: Verification that flows are deleted from the switch after the 10-second threshold.
3. **Controller Logging**: Real-time confirmation of `ofp_flow_mod` messages sent by POX.
