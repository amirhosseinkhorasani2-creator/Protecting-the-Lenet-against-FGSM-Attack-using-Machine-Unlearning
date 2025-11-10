# Train the model on the original training dataset
model = LeNet()
model.compile(optimizer='adam', loss='categorical_crossentropy',
metrics=['accuracy'])
model.fit(train_dataset, train_labels, batch_size=128, epochs=15,
validation_data=(test_dataset, test_labels))
# Evaluate the performance of the trained model on both the
original test dataset and adversarial test examples
accuracy = model.evaluate(test_dataset, test_labels)[1]
accuracy_adv = model.evaluate(fgsm_attack(model, test_dataset,
epsilon=0.1), test_labels)[1]
print('Accuracy on original test dataset:', accuracy)
print('Accuracy on adversarial test dataset:', accuracy_adv)
# Continue unlearning process until desired level of robustness is
achieved
while accuracy_adv < 0.9: # Set desired level of robustness to
90%
# Generate new adversarial examples and select subset for
unlearning
 adv_examples_for_unlearning = fgsm_attack(model,
test_dataset, epsilon=0.1)
 evaluated_adv_examples = evaluate_examples(model,
test_adv_examples, test_labels)
 selected_adv_examples =
adv_examples_for_unlearning(evaluated_adv_examples,
num_examples=100)
# Remove selected adversarial examples and retrain model
 clean_train_dataset = []
 clean_train_labels = []
 for i in range(len(train_dataset)):
 if i not in selected_adv_examples:
 clean_train_dataset.append(train_dataset[i])
 clean_train_labels.append(train_labels[i])
 model.fit(np.array(clean_train_dataset),
np.array(clean_train_labels), batch_size=128, epochs=15,
validation_data=(test_dataset, test_labels))
# Evaluate performance of updated model on both original and
adversarial test datasets
 accuracy = model.evaluate(test_dataset, test_labels)[1]
 accuracy_adv = model.evaluate(fgsm_attack(model,
test_dataset, epsilon=0.1), test_labels)[1]
 print('Accuracy on original test dataset:', accuracy)
 print('Accuracy on adversarial test dataset:', accuracy_adv)
