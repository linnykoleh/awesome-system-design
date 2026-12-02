<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Storage physics

<!-- END GENERATED: breadcrumb -->

# Storage physics

> [!NOTE]
> Source: the figures are third-party: the recording diagram is from Wikimedia Commons (see the caption under it); the HDD frames are from an online video, and the DRAM cell grid and the comparison table from web material (origin not identified).

## HDD

https://en.wikipedia.org/wiki/Hard_disk_drive

- `Magnetic storage` is a common storage technology used in many types of devices, including hard disk drives (`HDDs`). At its core, magnetic storage relies on the principles of `magnetism` to encode and store data on a rotating disk.
- Basic principles of magnetism and magnetic storage
- The basic components of a hard disk drive include one or more magnetic platters, a read/write head for each platter, and a spindle motor that rotates the platters at high speeds (usually between 5400 and 15000 revolutions per minute). The read/write head is mounted on a moving arm that can position it above the surface of the platter to read or write data.
- Data is written to the platter by encoding it as a series of magnetic bits, which are tiny areas of the platter that can be magnetized in either direction. The read/write head uses an electromagnet to create a magnetic field that magnetizes the appropriate bits to store the data. To read the data, the read/write head detects the magnetic field of the bits as they pass beneath it while the platters spin. The read/write head converts the magnetic signals into electrical signals that can be interpreted by the computer's processor
- A hard disk drive consists of:
  - `Platters` – magnetic disks where data is stored.
  - `Tracks` – concentric circles on the surface of the platters.
  - `Sectors` – small sections on the tracks (usually 512 or 4096 bytes).
  - `Clusters` – groups of sectors used by the file system.
-   The coordinates of a file are determined by the platter number, track, sector, and cluster where its data is located.

![1.png](../images/system.design.9/1.png)

<sub>Source: [Perpendicular Recording Diagram.svg](https://commons.wikimedia.org/wiki/File:Perpendicular_Recording_Diagram.svg) by TyIzaeL, Wikimedia Commons, public domain; cropped.</sub>

![2.png](../images/system.design.9/2.png)

![3.png](../images/system.design.9/3.png)

![4.png](../images/system.design.9/4.png)

![5.png](../images/system.design.9/5.png)

## RAM

- `Random Access Memory` (RAM) is a type of memory that is used to temporarily store data that the computer is currently
  using. RAM is different from permanent storage devices, such as hard disk drives and solid-state drives, in that it is
  volatile, meaning that the data it stores is lost when the computer is turned off.
- RAM is kind of volatile memory with O(1) ability to read and write
- How RAM designed? A single RAM cell, specifically in dynamic random-access memory (DRAM), works using a combination
  of a capacitor and a transistor to store a bit of data (either 0 or 1). Here's a breakdown of how it operates:
    - `Capacitor`:
        - The capacitor stores electric charge. If the capacitor is charged, it represents a binary "1." If it is not
          charged, it represents a binary "0." However, capacitors naturally discharge over time, which is why DRAM
          cells need to be refreshed regularly.
    - `Transistor`:
        - The transistor acts as a switch that controls access to the capacitor. It connects or disconnects the
          capacitor from the read/write circuitry.
        - When a word line is activated, it turns on the transistor, allowing data to be written to or read from the
          capacitor through a bit line.
- `Write Operation`. To write data, the word line activates the transistor, and the bit line sets the charge in the
  capacitor.
    - If a "1" is being written, the bit line applies a charge to the capacitor.
    - If a "0" is being written, no charge is applied (or the capacitor is discharged).
- `Read Operation`. During a read operation, the word line activates the transistor, connecting the capacitor to the bit
  line.
    - If the capacitor is charged (holding a "1"), some charge is transferred to the bit line, and a sense amplifier
      detects this as a "1."
    - If the capacitor is not charged (holding a "0"), no charge is transferred, and the sense amplifier detects a "0."

![6.png](../images/system.design.9/6.png)

## SSD

- SSDs use NAND flash memory to store data, which is a type of non-volatile memory that retains data even when power is removed. Unlike traditional magnetic storage devices, SSDs have no moving parts, which means they are less prone to mechanical failure and are more durable in general. They also have faster access times and transfer rates, which makes them ideal for applications that require high-speed data transfer, such as gaming, video editing, and virtualization.
- To write data to an SSD, the computer sends an electrical signal to the NAND flash memory, which changes the state of the memory cells to store the data. To read the data, the computer reads the electrical charge stored in the memory cells.
- While SSDs have many advantages over traditional magnetic storage devices, they also have some limitations. One of the main challenges with SSDs is that the memory cells have a limited lifespan, and can only be written to and erased a finite number of times before they wear out. This can lead to a phenomenon known as "write amplification", where the SSD must move data around to ensure that all the memory cells wear out at the same rate. Additionally, SSDs can be more expensive than traditional magnetic storage devices, especially at higher capacities.

## Comparison of HDD, SSD, and RAM

![7.png](../images/system.design.9/7.png)

<!-- BEGIN GENERATED: nav -->

---

← [DDoS attacks](ddos.md) · [Fundamentals](README.md) · [Backups](backups.md) →

<!-- END GENERATED: nav -->
