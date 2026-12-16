# Mobile IPv4 Handover Procedure Simulation Using Python

## Project Overview

This project presents an interactive Python-based simulation of Mobile IPv4 handover procedures, demonstrating how a mobile node maintains its permanent IP address while moving between different networks.

The simulation visualises agent discovery, Care-of Address allocation, registration, mobility binding, IP-in-IP tunnelling and inter-network handover using Matplotlib and IPyWidgets.

## Objectives

- Understand Mobile IPv4 network-layer mobility.
- Simulate movement between home and foreign networks.
- Demonstrate agent discovery and Care-of Address allocation.
- Visualise registration and mobility binding updates.
- Study IP-in-IP tunnelling and packet forwarding procedures.
- Develop an interactive graphical interface for handover analysis.

## Technologies Used

- Python
- Google Colab
- Matplotlib
- IPyWidgets
- IPv4 Networking
- Mobile IP
- Interactive Network Visualisation

## System Architecture

The simulation consists of a home network, two foreign networks and a correspondent node.

### Network Components

| Component | Function |
|---|---|
| Mobile Node (MN) | Mobile device moving between networks |
| Home Agent (HA) | Maintains mobility binding and forwards packets |
| Foreign Agent (FA) | Provides mobility support in a foreign network |
| Correspondent Node (CN) | Communicates with the mobile node |
| Care-of Address (CoA) | Represents the mobile node's current network location |

## Network Configuration

| Parameter | IP Address |
|---|---|
| Home Network | 192.168.1.0/24 |
| Mobile Node Home Address | 192.168.1.10 |
| Home Agent | 192.168.1.1 |
| Foreign Network 1 | 10.0.1.0/24 |
| Foreign Agent 1 | 10.0.1.1 |
| Care-of Address 1 | 10.0.1.10 |
| Foreign Network 2 | 10.0.2.0/24 |
| Foreign Agent 2 | 10.0.2.1 |
| Care-of Address 2 | 10.0.2.10 |
| Correspondent Node | 172.16.0.10 |

## Mobile IPv4 Handover Methodology

### 1. Agent Discovery

The mobile node moves from its home network to Foreign Network 1 and detects the Foreign Agent advertisement.

### 2. Care-of Address Allocation

The mobile node obtains a Care-of Address representing its current location while retaining its permanent home IP address.

### 3. Registration

The registration request is represented through the following signalling path:

    Mobile Node → Foreign Agent → Home Agent

The Home Agent establishes a mobility binding between the permanent home address and the current Care-of Address.

### 4. Packet Forwarding and Tunnelling

The simulation visualises the following packet forwarding path:

    Correspondent Node
           ↓
       Home Agent
           ↓
      IP-in-IP Tunnel
           ↓
      Foreign Agent
           ↓
       Mobile Node

### 5. Inter-Network Handover

The mobile node moves from Foreign Network 1 to Foreign Network 2.

A new Care-of Address is assigned, and the re-registration procedure is represented through the second Foreign Agent.

The Home Agent updates the mobility binding to reflect the new network location.

## Interactive GUI

The Python-based interactive interface provides the following controls:

- Agent Discovery
- Obtain Care-of Address
- Registration
- Send Data
- Handover
- Process Flow
- Final Result
- Reset Simulation

Matplotlib is used to visualise the network topology, mobile node location and tunnelling paths.

IPyWidgets provides interactive controls for executing individual stages of the mobility procedure.

## Simulation Results

| Parameter | Before Handover | After Handover |
|---|---|---|
| Home IP Address | 192.168.1.10 | 192.168.1.10 |
| Foreign Network | Network 1 | Network 2 |
| Foreign Agent | FA1 | FA2 |
| Care-of Address | 10.0.1.10 | 10.0.2.10 |
| Registration | FA1 to HA | FA2 to HA |
| Mobility Binding | Initial binding | Updated binding |

The simulation demonstrates that the mobile node retains its permanent home address while its Care-of Address and mobility binding change according to its current network location.

## Implementation Workflow

1. Initialise the mobile node in its home network.
2. Detect Foreign Agent 1.
3. Assign the first Care-of Address.
4. Demonstrate registration with the Home Agent.
5. Visualise packet forwarding through an IP-in-IP tunnel.
6. Move the mobile node to Foreign Network 2.
7. Assign the new Care-of Address.
8. Update the registration and mobility binding.
9. Display the final simulation state.

## Software Requirements

- Python 3
- Google Colab or Jupyter Notebook
- Matplotlib
- IPyWidgets

## Execution Procedure

1. Download or clone the repository.
2. Open the Python simulation in Google Colab or Jupyter Notebook.
3. Install the required Python libraries:

       pip install matplotlib ipywidgets

4. Execute the simulation code in a notebook cell.
5. Use the interactive buttons to observe each stage of the Mobile IPv4 handover procedure.

## Applications

- Mobile Communication Networks
- Network Mobility Management
- IP Networking
- Handover Procedure Studies
- Wireless Network Architecture
- Cellular Network Mobility Concepts
- Interactive Communication Protocol Learning

## Scope and Limitations

This project is an interactive, state-based educational simulation of Mobile IPv4 procedures rather than a complete packet-level protocol implementation.

Agent discovery, registration, mobility binding and tunnelling are represented through program states, graphical visualisation and simulated signalling messages.

The implementation does not establish actual IP tunnels, exchange real network packets or measure handover latency and packet loss.

## Conclusion

The project demonstrates the fundamental principles of Mobile IPv4, including permanent home addressing, Care-of Address allocation, registration, mobility binding and inter-network handover.

The interactive Python simulation provides practical understanding of network-layer mobility management and communication continuity concepts in mobile networking systems.
