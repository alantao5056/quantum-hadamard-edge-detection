# Quantum Hadamard Edge Detection
[Phase Shifters] Quantum Hadamard Edge Detection: exponential speed-up in image processing https://arxiv.org/pdf/2012.11036

## Description
In this project, we use quantum computing to try to find edges in an image and produce an output image that corresponds with the intensities of the edges. We implemented this using QPIE (Quantum Probability Image Encoding) and QHED (Quantum Hadamard Edge Detection). This is theoretically exponentially faster than classical computers because of the utilization of superposition to represent each pixel in an image. 

## Usage
1. Clone the repository
2. Download the necesary packages using `pip install`. 
3. Add your images into `images/original/input`
4. In `qhed-sim.ipynb`, run this function and tune the parameters as desired
```{python}
process_photos("../images/original/input", "../images/results/output", ["gray", "binary", "viridis"], block_size=256, threshold=0.1, amp_mult=2)
```
5. Wait a few moments for the edge detected photos be generated in `images/results/output`.

## Results
![city 3000x2002](./images/original/fun/city-3000x2002.jpg)
![city result 3000x2002](./images/results/fun/city-3000x2002-res-gray.png)

![car](./images/original/car_view/1.png)
![car result](./images/results/car_view/1-res-viridis.png)

![brain tumor](./images/original/tumor/04t.jpg)
![brain tumor result](./images/results/tumor/04-res-th0.05-amp2-viridis.png)
## Credits
### Sources
- Paper: https://arxiv.org/pdf/2012.11036
- Brain Tumor Images (Kaggle): https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset
- Satellite Images: https://images.google.com/
- City Images (Unsplash): https://unsplash.com/
- Pixel art: https://www.pixilart.com/

### Our Team
Team Phase Shifters

<img src="./images/logos/PHASESHIFTERS3.png" alt="drawing" width="200"/>

- Alan Tao
- Emil Ma
- Kyriq Barbee
- Nihan Palla

<small>This was a MIT BeaverWorks Quantum Software project. </small>