| Этап                                             | Тип события  | Название                     |
| ------------------------------------------------ | ------------ | ---------------------------- |
| Заказ создан и передан в checkout-сагу           | domain       | `OrderCreated`               |
| Товары успешно зарезервированы на складе         | domain       | `InventoryReserved`          |
| Не удалось зарезервировать товары                | failure      | `InventoryReservationFailed` |
| Инициирована оплата заказа                       | domain       | `PaymentRequested`           |
| Оплата прошла успешно                            | domain       | `PaymentSucceeded`           |
| Оплата отклонена платёжным провайдером           | failure      | `PaymentFailed`              |
| Карта сохранена для следующих оплат              | domain       | `PaymentMethodSaved`         |
| Инициировано создание доставки                   | domain       | `ShipmentRequested`          |
| Доставка создана, получен трек-номер             | domain       | `ShipmentCreated`            |
| Не удалось создать доставку                      | failure      | `ShipmentCreationFailed`     |
| Инициирован возврат средств покупателю           | compensation | `RefundRequested`            |
| Средства успешно возвращены                      | compensation | `RefundSucceeded`            |
| Не удалось выполнить возврат средств             | failure      | `RefundFailed`               |
| Резерв товара снят                               | compensation | `InventoryReleased`          |
| Заказ успешно завершил checkout и подтверждён    | domain       | `OrderConfirmed`             |
| Заказ отменён после ошибки/компенсации           | compensation | `OrderCancelled`             |
| Компенсация не завершена, нужна ручная обработка | failure      | `OrderCompensationPending`   |
