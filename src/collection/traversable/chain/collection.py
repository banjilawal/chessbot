# src/collection/traversable/chain/collection.traversable.py

"""
Module: collection.traversable.chain.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from collection import ChainIterator, DataStruct

from domain import Node

T = TypeVar("T", bound="Node")


class NodeChain(DataStruct, ABC, Generic[T]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Interface for defining reliable Tuple of unique items.

    Attributes:
        head: T
        tail: T
        size: int
        iterator: ChainIterator[T]

    Provides:
        is_empty: bool
        is_not_empty: bool
        is_cycle: bool

    Super Class:
        Collectable
    """
    _head: T
    _tail: T
    _size: int
    _iterator: ChainIterator
    
    def __init__(self):
        super().__init__()
        # --- Assure the terminals are empty nodes. ---#
        self._head = Node()
        self._tail = Node()
        # --- Set their previous and next pointers null to prevent cycles. ---#
        self._head.previous = None
        self._tail.next = None
        # --- Set up the forward and reverse links between the terminals. ---#
        self._head.next = self._tail
        self._tail.previous = self._head
        # --- Set the initial size ---#
        self._size = self._head.length + self._tail.length
        self._iterator = ChainIterator(self)
        
    @property
    def head(self) -> T:
        return self._head
    
    @property
    def tail(self) -> T:
        return self._tail
    
    @property
    def size(self) -> int:
        return self._size
    
    @size.setter
    def size(self, other: int):
        self._size = other
    
    @property
    def is_empty(self) -> bool:
        return (
                self._head.next == self._tail and
                self._tail.previous == self._head and
                self.head.previous is None and
                self.tail.next is None and
                self._size == 0
        )
    
    @property
    def is_not_empty(self) -> bool:
        return not self.is_empty
    
    @property
    def is_cycle(self) -> bool:
        return (
                self._head.next == self._tail and
                self._tail.previous == self._head and
                self._head.previous == self._tail and
                self._tail.next == self._head and
                self._size > 0
        )
    
    @property
    def is_not_cycle(self) -> bool:
        return not self.is_cycle
    
    @property
    def iterator(self) -> ChainIterator:
        return self._iterator
    
    # @abstractmethod
    # @LoggingLevelRouter.monitor
    # def add_node(self, node: T) -> InsertionResult:
    #     pass
    #
    # @abstractmethod
    # @LoggingLevelRouter.monitor
    # def remove_node(self, node: T) -> DeletionResult[T]:
    #     pass
    #
    # @abstractmethod
    # @LoggingLevelRouter.monitor
    # def find_node(self, node: Node[T]) -> SearchResult[List[T]]:
    #     pass
    #
    # @LoggingLevelRouter.monitor
    # def get_at_offset(self, index: int) -> SearchResult[List[T]]:
    #     method = f"{self.__class__.__name__}.get_by_index"
    #
    #     counter: int = 0
    #     cursor = self._head
    #     node: Node[T] = Node[T]()
    #
    #     if self.is_empty:
    #         return SearchResult.empty()
    #
    #     if index is None or index == 0:
    #         return SearchResult[[self._head.next]]
    #
    #     if index == -1 or index == self._size - 1:
    #         return SearchResult[[self._tail.previous]]
    #
    #     while counter < index and cursor.next is not None:
    #         cursor = cursor.next
    #         counter = counter + 1
    #     return SearchResult.success([cursor])
    #
    #
    # @LoggingLevelRouter.monitor
    # def remove_at_offset(self, offset: int) -> DeletionResult[T]:
    #     method = f"{self.__class__.__name__}.execute"
    #
    #     # Hand off get the node to the finder
    #     search = self.get_at_offset(offset)
    #
    #     # Handle the case where the search fails.
    #     if search.is_failure:
    #         # Send the exception in the result.
    #         return DeletionResult.failure(
    #             ChainException(
    #                 cls_mthd=method,
    #                 cls_name=self.__class__.__name__,
    #                 msg=ChainException.MSG,
    #                 err_code=ChainException.ERR_CODE,
    #                 ex=search.exception
    #             )
    #         )
    #     # Handle the case where there is nothing at the index.
    #     if search.is_empty:
    #         return DeletionResult.nothing_to_delete()
    #
    #     node = cast(Node[T], search.authorization_applicant[0])
    #     node.previous.next = node.next
    #     node.next.previous  = node.previous
    #     self._size = self._size - 1
    #
    #     node.previous = None
    #     node.next = None
    #
    #     return DeletionResult.success(node)
    #
    # @LoggingLevelRouter.monitor
    # def trim_head(self, offset: int) -> BuildResult[NodeChain[T]]:
    #     method = f"{self.__class__.__name__}.execute"
    #
    #     validation = self.offset_validator(offset)
    #     # Handle the case where the search fails.
    #     if valdation.is_failure:
    #         # Send the exception in the result.
    #         return BuildResult.failure(
    #             ChainException(
    #                 cls_mthd=method,
    #                 cls_name=self.__class__.__name__,
    #                 msg=ChainException.MSG,
    #                 err_code=ChainException.ERR_CODE,
    #                 ex=validation.exception
    #             )
    #         )
    #     counter = 0
    #     cursor = self.iterator.next()
    #     while self.iterator.has_next and counter < offset:
    #         counter = counter + 1
    #         cursor = self.iterator.next()
    #     self._head.next = cursor
    #     cursor.previous = self._head
    #     self._size = self._size - offset
    #     return BuildResult.success(self)
    #
    # @LoggingLevelRouter.monitor
    # def trim_tail(self, offset: int) -> BuildResult[NodeChain[T]]:
    #     method = f"{self.__class__.__name__}.execute"
    #
    #     validation = self.offset_validator(offset)
    #     # Handle the case where the search fails.
    #     if validation.is_failure:
    #         # Send the exception in the result.
    #         return BuildResult.failure(
    #             ChainException(
    #                 cls_mthd=method,
    #                 cls_name=self.__class__.__name__,
    #                 msg=ChainException.MSG,
    #                 err_code=ChainException.ERR_CODE,
    #                 ex=validation.exception
    #             )
    #         )
    #     counter = 0
    #     cursor = self.iterator.next()
    #     while self.iterator.has_next and counter < offset:
    #         counter = counter + 1
    #         cursor = self.iterator.next()
    #     self._tail.previous = cursor
    #     cursor.next = self._tail
    #     self._size = self._size - offset
    #     return BuildResult.success(self)
    #
    # def offset_validator(self, candidate: Any) -> ValidationResult[int]:
    #     method = f"{self.__class__.__name__}.execute"
    #
    #     if candidate is None:
    #         return ValidationResult.success(0)
    #
    #     if not isinstance(candidate, int):
    #         return DeletionResult.failure(
    #             ChainException(
    #                 cls_mthd=method,
    #                 cls_name=self.__class__.__name__,
    #                 msg=ChainException.MSG,
    #                 err_code=ChainException.ERR_CODE,
    #                 ex=search.exception
    #             )
    #         )
    #     offset = cast(int, candidate)
    #
    #     # Handle the case where the index is out of bounds.
    #     if abs(offset) >= self.size:
    #         # Send the exception in the result.
    #         return ValidationResult.failure(
    #             ChainException(
    #                 cls_mthd=method,
    #                 cls_name=self.__class__.__name__,
    #                 msg=ChainException.MSG,
    #                 err_code=ChainException.ERR_CODE,
    #                 ex=ListIndexOutOfBoundsException(
    #                     cls_mthd=method,
    #                     cls_name=self.__class__.__name__,
    #                     msg=ListIndexOutOfBoundsException.MSG,
    #                     err_code=ListIndexOutOfBoundsException.ERR_CODE,
    #                 )
    #             )
    #         )
    #     if offset < 0:
    #         return ValidationResult.success(self.size - (1 + offset))
        
