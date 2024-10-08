# YOLOv7 Bubble

## Name
Comparative Assessment of YOLOv5 and YOLOv7 for Bubble Detection and Segmentation in Fluid Systems: An Experimental Study

## Description
Bubble detection and segmentation in fluid systems is essential for numerous industrial domains such as fluid dynamics, chemical engineering and pharmaceutical manufacturing. This study presents a comparative assessment of two state-of-the-art deep learning architectures, YOLOv5 and YOLOv7, for the job of detecting and segmenting bubbles in intricate fluid flows. YOLO (You Only Look Once) architectures have shown promising efficiency and real-time performance capabilities in object detection and segmentation, YOLOv5, an evolution of the YOLO architecture presents improvements in both speed and accuracy. YOLOv7, a recent iteration, developed upon the strength of YOLOv5 with additional advancements in detection capabilities. We evaluate both models using a dataset of bubble images generated from experimental fluid flow scenarios. The findings of our comparative study reveal insights into the powers and limitations of YOLOv5 [1], and YOLOv7 for bubble detection and segmentation tasks. The YOLOv7 and YOLOv5 models exhibit competitive performance by consistently surpassing the mAP@50-95 values of 0.84 for box and 0.73 for mask segmentation. High precision values of 0.98 and above are obtained for bounding box detection and 0.97 for mask segmentation. Similarly, high recall values of 0.97 for box and 0.96 for mask are obtained. Based on qualitative and quantitative analysis, this study highlights differences in their detection, segmentation accuracy, and computational requirements. Finally, the study emphasizes on the trade-offs between accuracy and efficiency in deploying YOLOv5 and YOLOv7 models for bubble detection and segmentation tasks, based on the appropriateness of each model for different real-world fluid dynamics applications.

## Visuals
The figure presents a qualitative comparison of the detection and segmentation capabilities of YOLOv7, YOLOv7x, and YOLOv5 models (s, m, and x) [1], on a test dataset containing images with small bubbles. The first column displays the raw images. The subsequent columns show the results obtained using YOLOv5s, YOLOv5m, YOLOv5x, YOLOv7, and YOLOv7x respectively.
![alt text](pred.png)

## Installation
It is imperative to get oneself familiar with Ultralytics YOLOv5 Docs [2] for full documentation on training, testing and deployment. The YOLOv7 segmentation models were trained for the bubble dataset using GitHub repository [3]. Refer to the link for installation of specific library and packagaes.

## Usage
After successful installation of the above GitHub repository at your local system, follow the command file for training, validation, testing of the YOLOv7 segementation models.

## Dataset Preparation
The overview working flow of the generating automatic labeling process using the Segment Anything (SA) model [4]. Once the images and corresponding labels were generated using SAM model, Roboflow [5], was used to manually correct the mislabeled bubbles and finally create an appropriate custom dataset for training the PyTorch-based YOLOv5 and YOLOv7 models for instance segmentation. The entire workflow of ascertainment of the custom dataset [6], is shown in the figure below:
![alt text](yolo_dataset.png)
## Training Setup
In this study, YOLOv7 experiment deploys Python 3.8.10 and PyTorch 2.3.1+cu118 framework. It trains and tests on a system with an AMD EPYC 776364-bit CPU @ 2.44GHz with 64GB installed RAM and NVIDIA A40-24Q graphics card with 24GB dedicated GPU memory on Windows 11, with VS Code 1.92.2 as the code editor. The code used for training YOLOv7 model is available from the GitHub: https://github.com/WongKinYiu/yolov7/tree/u7 (U7 branch). The repository contains two instance segmentation models: YOLOv7s (small), and YOLOv7x (large). Specific details about the two models will be mentioned in the upcoming section.
The ascertained results showed that the pre-trained models performed slightly better than the models trained from scratch for all two configurations of YOLOv7 by a margin of 0.8-1.2%. Therefore, it is better to use the pre-trained model configurations, as transfer learning is faster and more efficient although bubbles were not part of the training data in the COCO dataset.
The table below provides the information regarding model summary for YOLOv5 (s, m, x) [6], and YOLOv7, YOLOv7x pre-trained models.

| Model | Best Epoch | Time (hours) | Layers | Parameters | GFLOPs |
|---|---|---|---|---|---|
| YOLOv5s-seg.pt | 264 | 7.65 | 165 | 7.39 | 25.7 |
| YOLOv5m-seg.pt | 258 | 10.11 | 220 | 21.65 | 69.8 |
| YOLOv5x-seg.pt | 271 | 17.88 | 330 | 88.24 | 264 |
| YOLOv7-seg.pt | 268 | 26.16 | 417 | 37.86 | 142.6|
| YOLOv7x-seg.pt | 282 | 30.37 | 481 | 72.33 | 229.7|

![alt text](train_val_losses.png)
YOLOv5, and YOLOv7 models training result, the above figure shows the qualitative results for training and validation losses (Y-axis) for the YOLOv5 (s, m, x), YOLOv7, and YOLOv7x pre-trained models for 300 epochs (X-axis), during training all models achieved the best training results before 300 epochs. 

## Results
YOLOv5 and YOLOv7 models evaluation on the test dataset, the table shows the quantitative results for Precision, Recall, mAP50, and mAP50-95 for both bounding box and mask for the YOLOv5 (s, m, x), and YOLOv7 models.

| Model          | Box_Precision | Box_Recall | Box_mAP50 | Box_mAP50-95 | Mask_Precision | Mask_Recall | Mask_mAP50 | Mask_mAP50-95 |
| -------------- | -------------- | ---------- | ---------- | -------------- | -------------- | ---------- | ---------- | -------------- |
| YOLOv5s-seg.pt |           0.986 |        0.973 |       0.988 |          0.848 |            0.976 |         0.962 |        0.98  |           0.738 |
| YOLOv5m-seg.pt |           0.987 |        0.977 |       0.989 |          0.856 |            0.977 |         0.963 |        0.982 |           0.742 |
| YOLOv5x-seg.pt |           0.986 |        0.979 |       0.989 |          0.856 |            0.978 |         0.967 |        0.982 |           0.743 |
| YOLOv7-seg.pt |           0.988 |        0.978 |       0.989 |          0.852 |            0.976 |         0.971 |        0.983 |           0.750 |
| YOLOv7x-seg.pt |           0.985 |        0.981 |       0.988 |          0.851 |            0.977 |         0.969 |        0.983 |           0.746 |

## Support
For enquiry related to the project, please contact: Amit Sharma (sharma@iob.rwth-aachen.de), Doctoral Researcher, RWTH Aachen University, Germany.

## Authors and acknowledgment
I am eternally greatful to Thomas Echterhof, Moritz Eickhoff, and Christian Wuppermann at Department for Industrial Furnace & Heat Engineering, RWTH Aachen University, for their constant support and review of the scientific work for this project. Special acknowledgement to Lilly Schulte for helping with setup of this GitLab repository.

## License
For open source projects, say how it is licensed.

## References
[1] https://git.rwth-aachen.de/sharma1/yolov5_bubble.
[2] G. Jocher, et al., ultralytics/yolov5: v6.0 - YOLOv5n ‘Nano’ models, Roboflow integration, TensorFlow export, OpenCV DNN support, https://doi.org/10.5281/ zenodo.5563715, Oct. 2, https://github.com/ultralytics/yolov5.
[3] https://github.com/WongKinYiu/yolov7/tree/u7.
[4] Kirillov, Alexander & Mintun, Eric & Ravi, Nikhila & Mao, Hanzi & Rolland, Chloe & Gustafson, Laura & Xiao, Tete & Whitehead, Spencer & Berg, Alexander & Lo, Wan-Yen & Dollár, Piotr & Girshick, Ross. (2023). Segment Anything. https://github.com/facebookresearch/segment-anything.
[5] Dwyer, B., Nelson, J. (2022), Solawetz, J., et. al. Roboflow (Version 1.0) [Software]. Available from https://roboflow.com. computer vision.
[6] https://www.preprints.org/manuscript/202408.1050/v1
[] Haas, Tim and Schubert, Christian and Eickhoff, Moritz and Pfeifer, Herbert. BubCNN: Bubble detection using Faster RCNN and shape regression network.     Chemical Engineering Science, 2020.



